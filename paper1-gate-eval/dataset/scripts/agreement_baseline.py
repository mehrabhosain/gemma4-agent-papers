"""Offline, three-seed behavioral agreement on FINAL code (oracle label: hid).

  C:\\Python313\\python.exe -B experiment/agreement_baseline.py --selftest
  python experiment/agreement_baseline.py experiment/runs/e4b --problems problems.jsonl

--problems is an OPTIONAL LOCAL JSON list/task-id map or JSONL of task_id,
entry_point, prompt. No dataset imports, downloads, model calls or network code.
Without it, entry points/docstrings are inferred from saved candidate code and
the report explicitly identifies this weaker provenance (records omit prompts).

All three proposals remain in the denominator. A unique group of >=2 successful
identical output vectors is the majority; ties, errors and empty input pools do
not count as agreement. Unanimity requires three successful identical vectors.
Each accepted proposal is scored separately, just as in analyze.py; this is not
an oracle-selected best-of-three result. Equal outputs do not imply correctness.

Only literal or simple literal-variable call arguments are extracted; unsupported
calls are counted, never executed to discover inputs. Expected outputs/assertions
are not used. Inputs are pooled across all seeds and repair histories BEFORE any
candidate executes. Every call runs in a fresh process with the same inputs.
Returns, printed stdout AND post-call arguments are compared, with type-aware serialization.

--first-attempt scores the FIRST-ATTEMPT code (code0, oracle label hid0) and pools
inputs only from the prompt docstrings and the three seeds' code0 (their own
test_evidence): no repaired code, no repair-history tests, no reviewer tests. This
is the cheapest agreement baseline, one generation per seed, comparable with G1.

WARNING: subprocess isolation is NOT a security sandbox. Saved Python can access
the host. Use an externally isolated, offline environment for untrusted records.
Timeouts/output limits are availability measures, not a security boundary.
"""
import argparse
import ast
import collections
import contextlib
import doctest
import io
import json
import math
from pathlib import Path
import re
import subprocess
import sys
import tempfile


def frozen(value):
    """Deterministic JSON-compatible encoding; never repr arbitrary objects."""
    t = type(value)
    if value is None:
        return ['none']
    if t in (bool, int, str):
        return [t.__name__, value]
    if t is float:
        if not math.isfinite(value):
            raise ValueError('nonfinite output')
        return ['float', value.hex()]
    if t is complex:
        return ['complex', frozen(value.real), frozen(value.imag)]
    if t is bytes:
        return ['bytes', value.hex()]
    if t in (list, tuple):
        return [t.__name__, [frozen(v) for v in value]]
    if t in (set, frozenset):
        return [t.__name__, sorted([frozen(v) for v in value], key=repr)]
    if t is dict:
        return ['dict', sorted([[frozen(k), frozen(v)] for k, v in value.items()], key=repr)]
    raise ValueError('unsupported output type: ' + t.__name__)


def literal(node, env):
    if isinstance(node, ast.Name) and node.id in env:
        return env[node.id]
    if isinstance(node, (ast.List, ast.Tuple, ast.Set)):
        values = [literal(n, env) for n in node.elts]
        return {ast.List: list, ast.Tuple: tuple, ast.Set: set}[type(node)](values)
    if isinstance(node, ast.Dict):
        return {literal(k, env): literal(v, env) for k, v in zip(node.keys, node.values)}
    return ast.literal_eval(node)


def no_mutable_aliases(value, seen=None):
    seen = set() if seen is None else seen
    if type(value) in (list, dict, set):
        if id(value) in seen:
            raise ValueError('aliased mutable input cannot round-trip as literals')
        seen.add(id(value))
    if type(value) in (list, tuple, set, frozenset):
        for item in value:
            no_mutable_aliases(item, seen)
    elif type(value) is dict:
        for k, v in value.items():
            no_mutable_aliases(k, seen)
            no_mutable_aliases(v, seen)


def call_sites(source, entry, test_only=False):
    calls, skipped = [], 0
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return [], 1

    def scan(statements, env, collect=True):
        nonlocal skipped
        for stmt in statements:
            if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef)):
                if not test_only or stmt.name in ('test_evidence', 'test_review'):
                    scan(stmt.body, dict(env), True)
                continue
            # Control flow may reassign variables before a call; only literal
            # arguments inside such statements are safe to recover statically.
            active_env = {} if isinstance(stmt, (ast.If, ast.For, ast.While, ast.Try, ast.With, ast.Match)) else env
            # Do not pretend that loop/branch-local variables have known values.
            for node in ast.walk(stmt):
                if collect and isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == entry:
                    try:
                        if any(k.arg is None for k in node.keywords):
                            raise ValueError('**kwargs')
                        args = tuple(literal(n, active_env) for n in node.args)
                        kw = {k.arg: literal(k.value, active_env) for k in node.keywords}
                        frozen((args, kw))
                        no_mutable_aliases((args, kw))
                        calls.append((args, kw))
                    except (ValueError, TypeError, KeyError, SyntaxError):
                        skipped += 1
            if isinstance(stmt, (ast.Assign, ast.AnnAssign)):
                targets = stmt.targets if isinstance(stmt, ast.Assign) else [stmt.target]
                for target in targets:
                    if isinstance(target, ast.Name):
                        env.pop(target.id, None)
                        try:
                            env[target.id] = literal(stmt.value, env)
                        except (ValueError, TypeError, KeyError, SyntaxError):
                            pass
            # Calls can mutate named arguments; other statements can bind names.
            # Drop these bindings rather than use stale input values.
            has_call = any(isinstance(n, ast.Call) for n in ast.walk(stmt))
            if has_call or not isinstance(stmt, (ast.Assign, ast.AnnAssign)):
                for node in ast.walk(stmt):
                    if isinstance(node, ast.Name) and (isinstance(node.ctx, ast.Store) or has_call):
                        env.pop(node.id, None)
    scan(tree.body, {}, not test_only)
    return calls, skipped


def docstrings(source):
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return []
    return [ast.get_docstring(n, clean=False) for n in ast.walk(tree)
            if isinstance(n, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
            and ast.get_docstring(n, clean=False)]


def entry_point(records, problem):
    if problem.get('entry_point'):
        return problem['entry_point']
    explicit = {r['entry_point'] for r in records if r.get('entry_point')}
    if len(explicit) == 1:
        return explicit.pop()
    candidates, documented = set(), set()
    for r in records:
        try:
            tree = ast.parse(r['code0'])
        except (SyntaxError, KeyError):
            continue
        for n in tree.body:
            if isinstance(n, ast.FunctionDef) and not n.name.startswith('test_'):
                candidates.add(n.name)
                if ast.get_docstring(n):
                    documented.add(n.name)
    choices = documented or candidates
    if len(choices) != 1:
        raise ValueError('entry point ambiguous/missing; supply --problems')
    return choices.pop()


def input_pool(records, problem, entry, first_attempt=False):
    """Inputs = prompt doctest calls + literal calls inside test functions of the saved code.
    first_attempt restricts the saved code to code0 (no repaired code, repair history or reviewer tests)."""
    pool, skipped, seen = [], 0, set()
    texts = []
    if problem.get('prompt'):
        texts += docstrings(problem['prompt']) or [problem['prompt']]
    else:
        for r in records:
            for code in ([r.get('code0', '')] if first_attempt else [r.get('code0', ''), r['code']]):
                texts += docstrings(code)
    for text in texts:
        try:
            examples = doctest.DocTestParser().get_examples(text)
        except ValueError:
            skipped += 1
            continue
        # Shared assignments across >>> examples are supported without running them.
        calls, n = call_sites('\n'.join(e.source for e in examples), entry)
        pool += calls
        skipped += n
    for r in records:
        sources = [r.get('code0', '')] if first_attempt else \
            [r.get('code0', ''), r['code'], *r.get('codes', []), r.get('review_code', '')]
        for code in dict.fromkeys(sources):
            calls, n = call_sites(code, entry, test_only=True)
            pool += calls
            skipped += n
    unique = []
    for args, kw in pool:
        # repr only on literal input structures, never model-produced objects.
        key = json.dumps(frozen((args, kw)), sort_keys=True)
        if key not in seen:
            seen.add(key)
            unique.append((args, kw))
    return unique, skipped


def solution_only(code):
    """Match gate_eval's submitted artifact: remove top-level evidence definitions."""
    tree = ast.parse(code)
    lines = code.splitlines()
    for n in tree.body:
        if isinstance(n, ast.FunctionDef) and n.name == 'test_evidence':
            start = min([n.lineno] + [d.lineno for d in n.decorator_list]) - 1
            lines[start:n.end_lineno] = [''] * (n.end_lineno - start)
    return '\n'.join(lines)


def worker(payload, output):
    """No oracle labels or reviewer assertions enter the execution child."""
    namespace = {'__name__': '__candidate__'}
    # Deserialize only literals emitted by the parent, with no pickle/eval.
    args = ast.literal_eval(payload['args'])
    kwargs = ast.literal_eval(payload['kwargs'])
    exec(compile(payload['code'], '<candidate>', 'exec'), namespace)
    class BoundedText(io.StringIO):
        def write(self, text):
            if self.tell() + len(text) > 1_000_000:
                raise ValueError('oversize stdout')
            return super().write(text)
    printed = BoundedText()
    with contextlib.redirect_stdout(printed):
        result = namespace[payload['entry']](*args, **kwargs)
    value = frozen((result, args, kwargs, printed.getvalue()))
    Path(output).write_text(json.dumps(value, allow_nan=False), encoding='utf-8')


def vector(code, entry, inputs, timeout):
    try:
        code = solution_only(code)
    except SyntaxError:
        return None, 'syntax error'
    outputs = []
    # All temporary files stay inside this project, including under --selftest.
    for args, kwargs in inputs:
        with tempfile.TemporaryDirectory(prefix='_agreement_', dir=Path(__file__).resolve().parent) as tmp:
            output = Path(tmp) / 'result.json'
            payload = dict(code=code, entry=entry, args=repr(args), kwargs=repr(kwargs))
            try:
                run = subprocess.run([sys.executable, '-I', '-B', str(Path(__file__).resolve()),
                                      '--worker', str(output)], input=json.dumps(payload),
                                     text=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                     cwd=tmp, timeout=timeout)
                if run.returncode or not output.exists():
                    return None, 'execution error or missing result'
                if output.stat().st_size > 1_000_000:
                    return None, 'oversize result'
                outputs.append(json.loads(output.read_text(encoding='utf-8')))
            except subprocess.TimeoutExpired:
                return None, 'timeout'
            except (OSError, ValueError, RecursionError):
                return None, 'invalid result'
    return json.dumps(outputs, sort_keys=True), None


def decisions(vectors):
    counts = collections.Counter(v for v in vectors if v is not None)
    best = max(counts.values(), default=0)
    winners = [v for v, n in counts.items() if n == best]
    majority = [best >= 2 and len(winners) == 1 and v == winners[0] for v in vectors]
    unanimous = [len(vectors) == 3 and best == 3] * len(vectors)
    return majority, unanimous


def metrics(records, accepted, label='hid'):
    n = len(records)
    a = sum(accepted)
    tp = sum(ok and r[label] for r, ok in zip(records, accepted))
    return dict(n=n, accepted=a, correct_accepted=tp, false_accepted=a-tp,
                yield_per_100=100*tp/n if n else None,
                false_accepts_per_100=100*(a-tp)/n if n else None,
                precision=tp/a if a else None)


def evaluate(records, problems, timeout=3, first_attempt=False):
    code_key, label = ('code0', 'hid0') if first_attempt else ('code', 'hid')
    by = collections.defaultdict(list)
    for r in records:
        if type(r.get(label)) is not bool or not isinstance(r.get(code_key), str):
            raise ValueError(f'each record needs {code_key} and boolean {label}')
        by[r['task_id']].append(r)
    if not by:
        raise ValueError('no records')
    expected_seeds = {r['seed'] for r in records}
    if len(expected_seeds) != 3:
        raise ValueError('expected exactly three distinct seeds')
    majority, unanimous, ordered, details = [], [], [], []
    for task, rs in sorted(by.items()):
        if len(rs) != 3 or {r['seed'] for r in rs} != expected_seeds:
            raise ValueError(f'{task}: missing/duplicate seeds; need same three seeds per task')
        problem = problems.get(task, {})
        detail = dict(task_id=task, seeds=[r['seed'] for r in rs],
                      doctest_source='local prompt' if problem.get('prompt') else 'candidate docstrings (untrusted fallback)')
        try:
            entry = entry_point(rs, problem)
            inputs, skipped = input_pool(rs, problem, entry, first_attempt)
            detail.update(entry_point=entry, inputs=[dict(args=repr(a), kwargs=repr(k)) for a, k in inputs],
                          skipped_calls=skipped)
            results = [vector(r[code_key], entry, inputs, timeout) for r in rs] if inputs else [(None, 'no extractable inputs')]*3
        except ValueError as error:
            results = [(None, str(error))]*3
        vectors = [v for v, _ in results]
        ma, un = decisions(vectors)
        detail.update(errors=[e for _, e in results], majority=ma, unanimous=un,
                      group_sizes=sorted(collections.Counter(v for v in vectors if v is not None).values(), reverse=True))
        majority += ma
        unanimous += un
        ordered += rs
        details.append(detail)
    return dict(mode='first attempt (code0, hid0; inputs from docstrings + code0)' if first_attempt
                else 'repaired (code, hid; inputs from docstrings + all generated tests)',
                majority=metrics(ordered, majority, label), all_seeds_agree=metrics(ordered, unanimous, label),
                tasks=details)


def read_problems(path):
    if not path:
        return {}
    text = Path(path).read_text(encoding='utf-8-sig')
    obj = [json.loads(l) for l in text.splitlines() if l.strip()] if Path(path).suffix == '.jsonl' else json.loads(text)
    return {r['task_id']: r for r in obj} if isinstance(obj, list) else obj


def read_records(directory):
    records = []
    for path in sorted(Path(directory).glob('seed*.jsonl')):
        match = re.fullmatch(r'seed(-?\d+)\.jsonl', path.name)
        if not match:
            raise ValueError('unexpected seed filename: ' + path.name)
        for line, text in enumerate(path.read_text(encoding='utf-8-sig').splitlines(), 1):
            if text.strip():
                r = json.loads(text)
                if r.get('seed') != int(match[1]):
                    raise ValueError(f'{path}:{line}: seed differs from filename')
                records.append(r)
    return records


def selftest():
    problems = {'t': dict(entry_point='f', prompt='def f(x):\n    """>>> f(1)\n    1\n    """\n')}
    def rec(seed, body, hid):
        code = f'def f(x):\n    return {body}\n'
        return dict(task_id='t', seed=seed, code=code, code0=code, hid=hid, hid0=not hid,
                    review_code='def test_review():\n    assert f(2)==2\n    assert f(x_unknown)==3\n')
    records = [rec(0, 'x', True), rec(1, 'x', True), rec(2, '0', False)]
    report = evaluate(records, problems)
    assert report['majority']['accepted'] == 2 and report['majority']['precision'] == 1
    assert abs(report['majority']['yield_per_100'] - 200/3) < 1e-10
    assert report['all_seeds_agree']['accepted'] == 0
    assert len(report['tasks'][0]['inputs']) == 2 and report['tasks'][0]['skipped_calls'] > 0
    records[1] = rec(1, '0', False)
    report = evaluate(records, problems)
    assert report['majority']['false_accepted'] == 2 and report['majority']['precision'] == 0
    records[0] = rec(0, '0', False)
    assert evaluate(records, problems)['all_seeds_agree']['false_accepted'] == 3
    assert decisions(['a', 'b', 'c']) == ([False]*3, [False]*3)
    assert decisions([None]*3) == ([False]*3, [False]*3)
    assert decisions(['a', 'a', None])[0] == [True, True, False]
    assert frozen(True) != frozen(1) and frozen([1]) != frozen((1,))
    assert call_sites('f(99)\ndef test_review():\n    assert f(2)==2', 'f', True)[0] == [((2,), {})]
    assert call_sites('x=[1]\nx.append(2)\nf(x)', 'f')[0] == []
    assert call_sites('x=[1]\nf(x,x)', 'f')[0] == []
    assert vector('def f(x): raise ValueError()', 'f', [((1,), {})], .5)[0] is None
    assert vector('def f(x):\n    while True: pass', 'f', [((1,), {})], .2)[1] == 'timeout'
    assert vector('import os\nos._exit(0)', 'f', [((1,), {})], .5)[0] is None
    a, _ = vector('def f(x):\n    x.append(1)', 'f', [(([],), {})], 1)
    b, _ = vector('def f(x): pass', 'f', [(([],), {})], 1)
    assert a != b
    a, _ = vector('def f(x): print(1)', 'f', [((1,), {})], 1)
    b, _ = vector('def f(x): print(2)', 'f', [((1,), {})], 1)
    assert a != b
    no_inputs = [dict(r, review_code='') for r in records]
    assert evaluate(no_inputs, {'t': {'entry_point': 'f'}})['majority']['accepted'] == 0
    # --first-attempt: scores code0 against hid0 and ignores repaired code and reviewer tests when pooling inputs
    first = [dict(r, code0='def f(x):\n    return 7\n', hid0=False) for r in records[:2]] + \
            [dict(records[2], code0='def f(x):\n    return 7\n', hid0=False, code='def f(x):\n    return x\n',
                  hid=True, review_code='def test_review():\n    assert f(5)==5\n')]
    rep = evaluate(first, problems, first_attempt=True)
    assert rep['majority']['accepted'] == 3 and rep['majority']['false_accepted'] == 3, rep['majority']
    assert rep['all_seeds_agree']['accepted'] == 3 and rep['tasks'][0]['inputs'] == [dict(args='(1,)', kwargs='{}')]
    assert evaluate(first, problems)['majority']['false_accepted'] == 2  # repaired mode still scores code/hid
    first[0]['code0'] = 'def f(x):\n    return 8\n'
    assert evaluate(first, problems, first_attempt=True)['majority'] ['accepted'] == 2
    try:
        evaluate([dict(r, hid0=None) for r in first], problems, first_attempt=True)
    except ValueError:
        pass
    else:
        raise AssertionError('first-attempt mode accepted a record without hid0')
    for malformed in (records[:2], records + [records[0]], [dict(r, hid=None) for r in records]):
        try:
            evaluate(malformed, problems)
        except ValueError:
            pass
        else:
            raise AssertionError('malformed records accepted')
    # Test JSONL loading as well as in-memory synthetic records.
    with tempfile.TemporaryDirectory(prefix='_agreement_test_', dir=Path(__file__).resolve().parent) as tmp:
        for r in records:
            (Path(tmp)/f"seed{r['seed']}.jsonl").write_text(json.dumps(r)+'\n', encoding='utf-8')
        assert read_records(tmp) == records
        spec = Path(tmp)/'problems.json'
        spec.write_text(json.dumps(problems), encoding='utf-8')
        cli = subprocess.run([sys.executable, '-B', str(Path(__file__).resolve()), tmp,
                              '--problems', str(spec)], capture_output=True, text=True, timeout=30)
        assert cli.returncode == 0, cli.stderr
        assert json.loads(cli.stdout)[tmp]['all_seeds_agree']['false_accepted'] == 3
    print('SELFTEST PASS: majority, unanimity, wrong consensus, hid labels, ties, errors, timeout,')
    print('early exit, mutation, literal extraction, empty inputs, first-attempt mode, schema and JSONL loading')


def main():
    if len(sys.argv) == 3 and sys.argv[1] == '--worker':
        worker(json.loads(sys.stdin.read()), sys.argv[2])
        return
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('directories', nargs='*', help='runs/<model> directories (each has seed*.jsonl)')
    ap.add_argument('--problems', help='local JSON/JSONL public prompts and entry points; never downloaded')
    ap.add_argument('--timeout', type=float, default=3, help='seconds per candidate/input process')
    ap.add_argument('--first-attempt', action='store_true',
                    help='score code0 against hid0; inputs from docstrings and code0 only (no repair, no reviewer)')
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args()
    if args.selftest:
        selftest()
        return
    if not args.directories or args.timeout <= 0:
        ap.error('supply run directories and a positive timeout, or --selftest')
    problems = read_problems(args.problems)
    reports = {str(Path(d)): evaluate(read_records(d), problems, args.timeout, args.first_attempt) for d in args.directories}
    print(json.dumps(reports, indent=2, allow_nan=False))


if __name__ == '__main__':
    main()
