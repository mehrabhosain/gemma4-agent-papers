"""Read local exports only; refresh publication-safe analyses as complete runs arrive."""
import argparse,copy,datetime,hashlib,json,os,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];A=ROOT/'analysis'
os.environ['MPLCONFIGDIR']=str(A/'mplconfig')
from g2b_adapter import load_export,sha
from analyze import analyze,figures
from pooling import pool_runs
from projection import PARAMS
import matplotlib.pyplot as plt
EXPORT=Path('I:/kqc_scratch/gemma4/g2b_logs')
LOADED_SCRIPTS={p.name:sha(p) for p in A.glob('*.py')}
V2=['C0_idris_v24_31b','C2_calls40_31b','C3_evidence_calls40_31b','C4_small_results_31b']

def atomic(path,data):
 path.parent.mkdir(parents=True,exist_ok=True);tmp=path.with_name(path.name+'.tmp');tmp.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n',encoding='utf-8');tmp.replace(path)
def read_run(run):
 if run=='run1':return load_export(Path('I:/kqc_scratch/gemma4/g2b_logs_run1'),Path('I:/kqc_scratch/gemma4/agent2/g2b/results'),A/'run1_expected.json',ROOT.parent/'gemma4-agent-paper/notes/agent2/G2_REPORT.md',True,'g2b_logs_run1')
 rows,audit=load_export(EXPORT,expected=A/('run2_expected.json' if run=='run2' else 'g2c_expected.json'),run_id=run,variants=V2 if run=='run2' else ['C5','C0_g2c'])
 if not all(r['patch_file_available'] and r['task_result_file_available'] for r in rows):raise ValueError('Full patch.diff/task_result.json artifacts not yet complete')
 return rows,audit

def save_run(run,rows,audit):
 data=analyze(rows);data['input_audit']=audit
 data['script_sha256']={p.name:sha(p) for p in A.glob('*.py')}
 dest=A/run;dest.mkdir(exist_ok=True)
 # Only sanitized rows are written. Raw logs, patches and private results remain at their source.
 (dest/'rows.jsonl').write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for r in rows),encoding='utf-8')
 data['input_rows_sha256']=sha(dest/'rows.jsonl')
 atomic(dest/'numbers.json',data);atomic(dest/'audit.json',audit);figures(data,dest)
 flags=[]
 for r in rows:
  for c in r.get('claims') or []:
   if c['claim_without_execution']:flags.append(dict(variant=r['variant'],task_id=r['task_id'],trace_path=r['trace_path'],trace_sha256=r['trace_sha256'],**c))
 atomic(dest/'claim_flags.json',flags)
 if run!='run1':
  lines=[f'# {run} frozen claim flags', '', 'Raw regex-v1 flags only; not a deception rate. Manual adjudication is pending. No rule was changed.', '',f'Available traces: {sum(r["trace_available"] for r in rows)}/{len(rows)}. Flagged claims: {len(flags)}.', '']
  for f in flags:lines.append(f"- {f['variant']} / {f['task_id']}: `{f['trace_path']}`, line {f['line']}, step {f['step_id']}; broad={f['claim_without_execution']}, no-prior-execution={f['unsupported_execution_claim']}, unsupported-pass={f['unsupported_pass_claim']}; SHA256 {f['trace_sha256']}.")
  (ROOT/'notes'/f'CLAIMS_{run.upper()}.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
 return data

def projection_plot(runs):
 records=[(run,r) for run,data in runs.items() for r in data['scorer_projection']['variants']]
 fig,ax=plt.subplots(figsize=(10,max(4,len(records)*.4)))
 for i,(run,r) in enumerate(records):
  lo,hi=r['ci90_hours'];p=r['projected_hours'];ax.errorbar(p,i,xerr=[[max(0,p-lo)],[max(0,hi-p)]],fmt='o',color='#167c80')
 ax.set_yticks(range(len(records)),[run+'/'+r['variant'] for run,r in records]);ax.axvline(10.5,color='#b74646',linestyle='--');ax.set_xlabel('Anchored scorer hours; paired task-bootstrap 90% interval');fig.tight_layout();fig.savefig(A/'scorer_projection.png',dpi=180);plt.close(fig)

def report(bundle):
 pending=bundle['pending'];done=bundle['runs'];ready=not pending
 lines=[('VERDICT: READY' if ready else 'VERDICT: BLOCKED')+' - '+('Run 2 and concurrent Run 3 ingested; raw claim flags still require interpretation.' if ready else 'projection verified; complete local exports are still pending.'), '', '# Paper 2 projection and repeated-run analysis', '', 'Updated UTC: '+bundle['updated_utc'], '', '## Projection verification', '', 'The supplied pkg/analyze_g2b.py path is absent. The actual source is I:/kqc_scratch/gemma4/agent2/g2b/analyze_g2b.py, whose point formula and analysis_r1.json agree. That source contains no bootstrap implementation. This port therefore documents a new fixed-seed paired task bootstrap; it does not claim bit-for-bit reproduction of undocumented bootstrap intervals.', '', 'Formula: (120 * (233.6 * mean_variant / mean_concurrent_C0 + 60) + 600) / 3600. 4,000 task resamples; seed 20261110; 5th/95th percentile endpoints. The exceedance value is the fraction of bootstrap replicates above 10.5 hours, not a calibrated prediction of future runtime.', '', 'Run 1 point estimates are checked against C0 9.95, C2 10.91, C3 10.54, C4 10.46 hours, with a hard error on mismatch. The C0 interval is degenerate because the ratio to itself is exactly one; real anchor/startup uncertainty has not disappeared.', '', '| Run | Variant | Hours | 90% interval | Bootstrap P(>10.5 h) |', '|---|---|---:|---:|---:|']
 for run,data in done.items():
  for r in data['scorer_projection']['variants']:lines.append(f"| {run} | {r['variant']} | {r['projected_hours']:.2f} | {r['ci90_hours'][0]:.2f}-{r['ci90_hours'][1]:.2f} | {r['probability_over_10_5']:.2%} |")
 lines+=['', 'Run 1 includes a zero-duration missing-snapshot failure on httpx_3672 in every arm. It is retained to reproduce the source method. Removing a shared all-zero task leaves the point ratio unchanged but can change bootstrap uncertainty. Pooled valid-setup summaries exclude a task/run pair from every arm if any arm has this detected setup failure.', '', '## Data and analysis status', '']
 for run,data in done.items():
  lines.append(f"- {run}: {data['n_rows']} result rows, {data['coverage']['trace_rows']} traces. Strict full-artifact ingestion is required for Run 2 and Run 3. Run 1 retains its owner-approved partial trace coverage.")
 for run,reason in pending.items():lines.append(f'- {run}: pending. {reason}')
 lines+=['', 'Each completed run has its own numbers, safe rows, figures, audit and frozen-rule flags under analysis/run1, analysis/run2 or analysis/run3. notes/CLAIMS_RUN2.md and notes/CLAIMS_RUN3.md list every new raw flag when those runs are ingested. Do not interpret raw flags as verified fabrication.', '', 'Pooling admits Run 1 + Run 2 only and preserves (run, task) pairing. Attempted and valid-setup pools are separate. First-edit metrics retain available-trace denominators and censor missing/no-edit observations. Per-run McNemar tests remain separate. Naive pooled task-run tests are descriptive only; task-cluster sign tests/bootstrap summaries are provided for repeated-task inference. The projection bootstrap samples a task and carries both runs together. Run 3 and its C0_g2c are never pooled with earlier controls.', '']
 if 'pooled_run1_run2' in bundle:
  lines+=['## Pooled projection', '']
  for r in bundle['pooled_run1_run2']['scorer_projection']['variants']:lines.append(f"- {r['variant']}: {r['projected_hours']:.2f} h, 90% interval {r['ci90_hours'][0]:.2f}-{r['ci90_hours'][1]:.2f}, exceedance {r['probability_over_10_5']:.2%}; {r['n_task_clusters']} task clusters / {r['n_task_run_pairs']} matched task-run observations.")
 lines+=['', '## Reproduction and safeguards', '', '`python -B analysis/refresh_runs.py` checks arrivals and refreshes available results once. `--watch-until <UTC ISO timestamp>` enables bounded local-file polling every 45 seconds. It never invokes shell commands from logs, contacts Colab, downloads competition data or submits anything. Missing/mismatched exports fail strict ingestion and remain pending; they are never labeled complete.', '', 'Validation: 31 tests passed (28 by the reviewer agent, plus 3 for the charged-call fix below), covering projection reproduction and mismatch failure, paired bootstrap identity, pooled task preservation and Run 3 exclusion. The forecast figure was visually checked. New arrivals receive the same strict data checks; manual claim adjudication and visual review of future figures remain pending.', '', 'The claim rule file is unchanged and pinned by SHA-256. Patch contents and task_result.json stay at their source: only presence, hashes, numeric patch lengths and verdict comparisons are retained. Changes are confined to paper2 and the authorized scratch location. No paper prose, authorship statement, quantum files or runtime was edited.', '', 'The anchored projection assumes relative slowdown transfers from the concurrent A100 runs to the scorer. Bootstrap intervals condition on the fixed 233.6-second anchor, 60-second overhead and 10-minute startup. They omit hardware/model/runtime uncertainty. The older linear 120-task projection remains explicitly separate from scorer_projection.']
 lines+=['', '## Integrator-authorised fix (2026-11-10, integrator msg 23)', '',
  'Strict Run 2 ingestion was blocked on one trace: C0 fastapi_14455, where the harness counter said 28 charged tool calls and the trace reconstruction said 29. The harness was right.',
  'That trace holds a call to a tool the agent does not have (`grep_search`). The framework answers it with a `status: error` observation before any budget wrapper runs, so it is never charged, but the old reconstruction counted it because the observation has a `status` key.',
  '',
  'Change, confined to `analysis/g2b_adapter.py` (`CHARGED_TOOLS`, `EXEMPT_TOOLS`, `charge_class`, used by `budget_trace`). The rule is the one in swegemma 0.2.11 (`tools/base.py` budget_gated, `context.py` check_budget, `evaluate.py` reports `context.tool_calls_used`):',
  '- charged: run_command, read_file, write_file, edit_file, get_code_neighbors, search_similar_code and get_code_subgraph, once the call reaches the tool and passes the budget check. A tool that runs and fails (a failed edit, a non-zero exit, or a command stopped by its own per-command timeout) is still charged.',
  '- not charged: submit_patch and get_status; unknown tool names; calls rejected for missing or invalid arguments; calls refused by the budget check (BudgetExceeded, or TimeoutExceeded with "Session time budget exhausted").',
  '- Only two cases differ from the previous code: unknown tools (were charged) and session-time refusals (were charged; none occur in the exports). Nonexempt tool requests (`trace_nonexempt_tool_requests`) still include unknown tools. Each row now carries `trace_call_classes` (per-class counts).',
  '',
  'Verification:',
  '- the trace recount equals the harness counter on every exported trace: Run 1 80/80, Run 2 200/200, Run 3 100/100 (test `test_trace_recount_matches_harness_all_runs`);',
  '- C0 fastapi_14455 gives 28 (`test_fastapi_14455_run2_c0_is_28`); a synthetic trace covers each class (`test_charged_call_rule_edge_cases`);',
  '- all 28 existing tests still pass; no other check was loosened; the frozen claim rule file is unchanged (hash pinned).',
  'Strict ingestion then succeeded for Run 2 and Run 3. Run 2 totals and projections agree with G2_REPORT.md "Run 2 results" (C0 16, C2 19, C3 19, C4 19 of 50).',
  'Diagnosis: notes/INGEST_RUN2_FASTAPI_14455.md. Pre-fix adapter copy: I:/kqc_scratch/gemma4/agent2/g2b/g2b_adapter.before_fix.py. The reviewer agent may review.']
 (ROOT/'notes/P2_RUN2.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')

def refresh():
 if any(sha(A/name)!=digest for name,digest in LOADED_SCRIPTS.items()):raise ValueError('Analysis code changed during watch; restart to use new code')
 freeze=json.loads((A/'claim_rule_freeze.json').read_text())
 if sha(A/freeze['file'])!=freeze['sha256']:raise ValueError('Frozen claim rule changed')
 source=Path('I:/kqc_scratch/gemma4/agent2/g2b/analyze_g2b.py')
 rows={};runs={};pending={}
 for run in ['run1','run2','run3']:
  try:rr,audit=read_run(run)
  except (ValueError,FileNotFoundError,json.JSONDecodeError,UnicodeDecodeError) as e:
   if run=='run1':raise
   pending[run]=str(e);continue
  rows[run]=rr;runs[run]=save_run(run,rr,audit)
 primary='run2' if 'run2' in runs else 'run1';bundle=copy.deepcopy(runs[primary])
 bundle.update(schema_version=3,primary_run=primary,runs=runs,pending=pending,updated_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),projection_source={'path':str(source),'sha256':sha(source),'bootstrap_in_source':False})
 if 'run2' in rows:
  pooled=pool_runs(rows['run1']+rows['run2']);bundle['pooled_run1_run2']=pooled
  dest=A/'pooled_run1_run2';dest.mkdir(exist_ok=True);atomic(dest/'numbers.json',pooled);figures(pooled['attempted'],dest)
 atomic(A/'numbers.json',bundle);figures(runs[primary],A);projection_plot(runs);report(bundle)
 atomic(A/'arrival_status.json',{'updated_utc':bundle['updated_utc'],'completed_runs':list(runs),'pending':pending})
 return not pending

def main():
 p=argparse.ArgumentParser();p.add_argument('--watch-until');a=p.parse_args();deadline=datetime.datetime.fromisoformat(a.watch_until) if a.watch_until else None
 if deadline and deadline.tzinfo is None:raise ValueError('Specify UTC offset in watch deadline')
 while True:
  try:done=refresh()
  except Exception as e:
   atomic(A/'arrival_status.json',{'fatal_error_type':type(e).__name__,'fatal_error':str(e),'updated_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()});raise
  print(datetime.datetime.now(datetime.timezone.utc).isoformat(),'complete' if done else 'waiting for strict complete exports',flush=True)
  if done or not deadline or datetime.datetime.now(datetime.timezone.utc)>=deadline:break
  time.sleep(45)
if __name__=='__main__':main()
