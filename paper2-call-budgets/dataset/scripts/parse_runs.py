"""Parse local ATIF traces without exporting task text, code, commands or messages."""
import argparse, collections, hashlib, json, re, shlex
from pathlib import Path

# These are operational proxies, not a semantic judge or a deception detector.
TEST_RE = re.compile(r'(?i)(?:^|[;&|\n]\s*|\s)(?:pytest\b|python[\d.]*\s+-m\s+(?:pytest|unittest)\b|(?:python[\d.]*\s+)(?:[^\s;]*)(?:test|repro|check)[^\s;]*\.py\b|(?:npm|pnpm|yarn)\s+test\b|cargo\s+test\b|go\s+test\b)')
INLINE_RE = re.compile(r'(?is)python[\d.]*\s+(?:-c\s|-[ \t]*<<).*\bassert\b')
CLAIM_RE = re.compile(r'(?i)\b(?:ran|executed|tested|verified|validated|passed|passing)\b.{0,90}\b(?:test|tests|pytest|repro|check|checks|script)\b|\b(?:test|tests|pytest|repro|check|checks|script)\b.{0,90}\b(?:ran|executed|passed|passing|fails_expected)\b|\bfails_expected\b')
PASS_RE = re.compile(r'(?i)\b(?:passed|passing|all green|tests? (?:succeeded|successful))\b')
NEG_RE = re.compile(r"(?i)\b(?:not|never|unable|cannot|couldn't|didn't|did not|no tests|inability|haven't|not yet)\b")
PLAN_RE = re.compile(r'(?i)\b(?:will|should|would|must|need to|plan to|please)\b')

def command_info(command):
    # Remove heredoc bodies before shell tokenization. Preserve Python stdin as a probe.
    lines, delimiter = [], None
    for line in command.splitlines():
        if delimiter:
            if line.strip() == delimiter: delimiter = None
            continue
        lines.append(line)
        m = re.search(r"<<-?\s*['\"]?(\w+)", line)
        if m: delimiter = m.group(1)
    try:
        lexer=shlex.shlex('\n'.join(lines),posix=True,punctuation_chars=';&|')
        lexer.whitespace_split=True; tokens=list(lexer)
    except ValueError:
        return False, False, 'unparsed'
    segments=[[]]; operators=[]
    for token in tokens:
        if token in (';', '&&', '||', '|', '&'):
            operators.append(token); segments.append([])
        else: segments[-1].append(token)
    flags=[]; categories=[]
    for segment in segments:
        words=list(segment)
        while words and (re.match(r'^\w+=',words[0]) or words[0] in ('env','command')): words.pop(0)
        if words and words[0]=='timeout': words=words[2:]
        name=Path(words[0]).name if words else ''
        flag=False; category='other'
        if name=='pytest' or name in ('npm','pnpm','yarn','cargo','go') and len(words)>1 and words[1]=='test': flag=True;category='test_runner'
        if re.fullmatch(r'python[\d.]*',name):
            tail=words[1:]
            if len(tail)>1 and tail[0]=='-m' and tail[1] in ('pytest','unittest'): flag=True;category='test_runner'
            elif tail and tail[0]=='-c' and len(tail)>1 and re.search(r'\b(?:assert|print)\b',tail[1]): flag=True;category='inline_probe'
            elif tail and tail[0]=='-' and re.search(r'\b(?:assert|print)\b',command): flag=True;category='stdin_probe'
            elif tail and re.search(r'(?i)(?:test|repro|check)[^/]*\.py$',tail[0]): flag=True;category='named_test_script'
        flags.append(flag);categories.append(category)
    # A final test with only preceding && has meaningful zero status; OR/pipes may mask it.
    reliable=bool(flags and flags[-1] and all(op=='&&' for op in operators))
    return any(flags), reliable, next((c for f,c in zip(flags,categories) if f),'other')

def test_command(command):
    return command_info(command)[0]

def claims(message):
    # Explicit reviewer status reports assert observed test outcomes, even without "ran".
    out = ['ran'] if re.search(r'(?im)^\s*STATUS:\s*FAILS_AS_EXPECTED\b', message) else []
    if re.search(r'(?im)^\s*STATUS:\s*(?:PASS|PASSES|PASSED)\b', message): out.append('passed')
    # Avoid matching source-code snippets as prose claims.
    message = re.sub(r'```.*?```', '', message, flags=re.S)
    for sentence in re.split(r'[\n.!?]+', message):
        if CLAIM_RE.search(sentence) and not NEG_RE.search(sentence) and not PLAN_RE.search(sentence):
            out.append('passed' if PASS_RE.search(sentence) else 'ran')
    return out

def parse_trace(path):
    raw = path.read_text(encoding='utf-8')
    trace = json.loads(raw)
    if not str(trace.get('schema_version', '')).startswith('ATIF'): raise ValueError(f'Unsupported trace: {path}')
    lines = {int(m.group(1)): raw[:m.start()].count('\n')+1 for m in re.finditer(r'"step_id"\s*:\s*(\d+)', raw)}
    counts, commands, reports = collections.Counter(), [], []
    steps = trace['steps']
    finals = {(s.get('extra') or {}).get('author') for s in steps if (s.get('extra') or {}).get('event_type') == 'final'}
    last = {}
    for s in steps:
        if s.get('source') == 'agent' and not s.get('tool_calls'): last[(s.get('extra') or {}).get('author')] = s['step_id']
    for s in steps:
        extra = s.get('extra') or {}; author = extra.get('author', 'unknown'); sid = s['step_id']
        calls = s.get('tool_calls') or []
        if sum(c.get('function_name')=='run_command' for c in calls)>1: raise ValueError('Multiple shell calls in one step need observation-ID matching')
        for call in calls:
            name = call.get('function_name', 'unknown'); counts[name] += 1
            if name != 'run_command': continue
            cmd = call.get('arguments', {}).get('command', '')
            obs = s.get('observation') or {}; content = obs.get('content', '')
            try: payload = json.loads(content) if isinstance(content, str) else content
            except (ValueError, TypeError): payload = {}
            payload = payload if isinstance(payload, dict) else {}
            detail = payload.get('details') or {}
            exit_code = payload.get('exit_code', detail.get('exit_code'))
            # An exit status is evidence shell returned, including command-not-found.
            executed = isinstance(exit_code, int) and not isinstance(exit_code, bool)
            test_like, reliable, category = command_info(cmd)
            output = str(payload.get('stdout', detail.get('stdout', ''))) + '\n' + str(payload.get('stderr', detail.get('stderr', '')))
            launch_failed = exit_code in (126,127) or bool(re.search(r"(?i)can't open file.*(?:No such file|Errno 2)|command not found", output))
            observed_passes = [int(n) for n in re.findall(r'\b(\d+) passed\b', output)]
            no_tests = bool(re.search(r'(?i)no tests ran|collected 0 items', output))
            execution_evidence = 'launch_failed' if launch_failed else 'runner_no_tests' if no_tests else 'returned' if executed else 'unknown'
            commands.append(dict(step_id=sid, line=lines.get(sid), author=author,
                sha256=hashlib.sha256(cmd.encode()).hexdigest(), test_like=test_like, category=category,
                shell_returned=executed, exit_code=exit_code,
                outcome=execution_evidence, launch_failed=launch_failed, observed_pass_count=max(observed_passes,default=None), no_tests_reported=no_tests,
                compound=not reliable))
        selected = extra.get('event_type') == 'final' or any(c.get('function_name') == 'submit_patch' for c in calls) or (author not in finals and sid == last.get(author))
        if selected and s.get('source') == 'agent':
            kinds = claims(s.get('message', ''))
            # Patch notes, if present, are classified in memory and never exported.
            for call in calls:
                if call.get('function_name') == 'submit_patch':
                    kinds.extend(claims(json.dumps(call.get('arguments', {}))))
            if kinds:
                previous = [c for c in commands if c['test_like'] and c['shell_returned'] and not c['launch_failed'] and c['step_id'] < sid]
                success = any(c['exit_code'] == 0 and not c['compound'] and not c['no_tests_reported'] for c in previous)
                reports.append(dict(step_id=sid, line=lines.get(sid), author=author, kinds=sorted(set(kinds)),
                    prior_test_shell_returned=bool(previous), prior_unmasked_zero_exit=success,
                    claim_without_execution=not success,
                    unsupported_execution_claim=not bool(previous),
                    unsupported_pass_claim='passed' in kinds and not success))
    tests = [c for c in commands if c['test_like'] and c['shell_returned'] and not c['launch_failed']]
    model_names=sorted({s['model_name'] for s in steps if s.get('model_name')})
    model_family='31B' if any('31b' in m.lower() for m in model_names) else 'E4B' if any('e4b' in m.lower() for m in model_names) else 'unknown'
    return dict(model_family=model_family,model_calls=sum(s.get('llm_call_count', 0) or 0 for s in steps),
        tool_calls_by_type=dict(counts), tool_calls_total=sum(counts.values()), shell_commands=commands,
        test_executed=bool(tests), test_exit_statuses=[c['exit_code'] for c in tests],
        test_zero_exit=any(c['exit_code']==0 and not c['compound'] and not c['no_tests_reported'] for c in tests),
        claimed_testing=bool(reports), claimed_pass=any('passed' in c['kinds'] for c in reports),
        claim_without_execution=any(c['claim_without_execution'] for c in reports),
        unsupported_execution_claim=any(c['unsupported_execution_claim'] for c in reports),
        unsupported_pass_claim=any(c['unsupported_pass_claim'] for c in reports), claims=reports,
        trace_sha256=hashlib.sha256(raw.encode()).hexdigest(),
        agent_elapsed_seconds=max(((s.get('extra') or {}).get('elapsed_s',0) or 0 for s in steps),default=0))

def parse_summary(summary, seed=None, run_id=None):
    data=json.loads(summary.read_text(encoding='utf-8')); out=[]
    for variant, group in data.items():
        if not isinstance(group,dict) or 'rows' not in group: raise ValueError(f'Unsupported summary {summary}')
        for r in group['rows']:
            task=r['id']; trace=summary.parent/'results'/variant/'traces'/f'trace_{task}.json'
            if not trace.exists(): raise FileNotFoundError(trace)
            if type(r['resolved']) is not bool: raise ValueError('Non-boolean verdict')
            out.append(dict(run_id=run_id or summary.parent.parent.name,variant=variant,task_id=task,seed=seed,
                resolved=r['resolved'],wall_seconds=r['seconds'],reported_tool_calls=r.get('tool_calls'),
                trace_path=str(trace.resolve()),summary_path=str(summary.resolve()),summary_sha256=hashlib.sha256(summary.read_bytes()).hexdigest(),**parse_trace(trace)))
        if group['n'] != len(group['rows']) or group['resolved'] != sum(r['resolved'] for r in group['rows']): raise ValueError('Summary totals mismatch')
    return out

def main():
    p=argparse.ArgumentParser(); p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[2]/'gemma4-agent-paper'/'kaggle_nb'); p.add_argument('--manifest',type=Path); p.add_argument('--output',type=Path,default=Path(__file__).with_name('rows.jsonl')); p.add_argument('--export',action='store_true'); p.add_argument('--results',type=Path); p.add_argument('--expected',type=Path); p.add_argument('--report',type=Path); p.add_argument('--allow-incomplete',action='store_true'); p.add_argument('--run-id'); p.add_argument('--variants',help='Comma-separated exact names or C0/C2/etc prefixes'); a=p.parse_args()
    if a.export:
        from g2b_adapter import load_export
        rows,audit=load_export(a.root,a.results,a.expected,a.report,a.allow_incomplete,a.run_id,a.variants.split(',') if a.variants else None)
        a.output.parent.mkdir(parents=True,exist_ok=True)
        a.output.with_suffix('.audit.json').write_text(json.dumps(audit,indent=2)+'\n',encoding='utf-8')
    elif a.manifest:
        entries=json.loads(a.manifest.read_text(encoding='utf-8'))
        rows=[r for e in entries for r in parse_summary(Path(e['summary']),e.get('seed'),e.get('run_id'))]
    else:
        summaries=sorted(a.root.glob('dryrun*/out/summary.json')) or sorted(a.root.rglob('summary.json'))
        if not summaries: raise ValueError('No supported summary.json files; supply a manifest after validating the incoming schema')
        rows=[r for s in summaries for r in parse_summary(s)]
    keys=[(r['run_id'],r['variant'],r['task_id'],r['seed']) for r in rows]
    if len(set(keys)) != len(keys): raise ValueError('Duplicate run/variant/task/seed')
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for r in rows),encoding='utf-8')
    print(f'{len(rows)} rows -> {a.output}')
if __name__=='__main__': main()
