"""Read-only adapter for exported G2b trajectories and optional shard summaries.
No raw command, code, patch, message, error text, or test output is exported.
"""
import ast,collections,hashlib,json,re
from pathlib import Path
from frozen_claim_rules_v1 import parse_trace

LABELS=['model_calls','tool_calls_by_type','tool_calls_total','shell_commands','test_executed','test_exit_statuses','test_zero_exit','claimed_testing','claimed_pass','claim_without_execution','unsupported_execution_claim','unsupported_pass_claim','claims','trace_sha256','agent_elapsed_seconds']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def payload(step):
 try:
  o=json.loads((step.get('observation') or {}).get('content','{}'))
  return o if isinstance(o,dict) else {}
 except (ValueError,TypeError):return {}
def repo_path(value):
 if not isinstance(value,str):return False
 v=value.replace('\\','/')
 return bool(v and not v.startswith(('/tmp/','/var/','/dev/')) and (not v.startswith('/') or v.startswith('/workspace/')) and '..' not in v.split('/'))
def source_path(value):
 if not repo_path(value):return False
 v=value.lower().replace('\\','/');base=v.rsplit('/',1)[-1]
 return not (any(x in ('tests','test','__pycache__') for x in v.split('/')) or re.search(r'test|repro|check|conftest',base))
def shell_targets(cmd):
 # High-specificity literal-path detector; indirect writes remain uncertain.
 targets=[]
 for m in re.finditer(r'''(?m)(?:^|[;&]\s*)\s*(?:cat|printf|echo)\b[^\n]*?(?<![<])>{1,2}\s*['"]?([^\s'";]+)''',cmd):targets.append(m.group(1))
 for m in re.finditer(r'''\bopen\(\s*['"]([^'"]+)['"]\s*,\s*['"][wax][+b]?['"]''',cmd):targets.append(m.group(1))
 for m in re.finditer(r'''(?:Path\(\s*['"]([^'"]+)['"]\s*\)|['"]([^'"]+)['"])\.(?:write_text|write_bytes)\(''',cmd):targets.append(m.group(1) or m.group(2))
 if re.match(r'\s*(?:sed|perl)\b',cmd) and re.search(r'\s-i\b',cmd):
  import shlex
  try:targets.append(shlex.split(cmd)[-1])
  except ValueError:pass
 return targets

# Charged-call rule of the hosts' harness, swegemma 0.2.11 (integrator-authorised fix, 2026-11-10; source: swegemma/tools/base.py
# budget_gated, swegemma/context.py check_budget, swegemma/evaluate.py tool_calls=context.tool_calls_used):
# - charged: the budget-gated tools with count_tool_call=True (CHARGED_TOOLS), once the call reaches the wrapper and passes check_budget;
#   a tool that runs and then fails (FileEditError, a non-zero exit, or a command that hits its own per-command timeout,
#   'Command timed out after N seconds') is still charged;
# - not charged: submit_patch and get_status (count_tool_call=False); a tool name the agent does not have (the framework answers
#   "Tool '<name>' not found" before any wrapper); calls the framework rejects for missing/invalid arguments ({"error": ...} without status);
#   calls refused by check_budget: BudgetExceeded, or TimeoutExceeded with 'Session time budget exhausted'.
# With this rule the trace recount equals the harness counter on every exported Run 1, Run 2 and Run 3 trace (test_run1.py).
CHARGED_TOOLS=frozenset({'run_command','read_file','write_file','edit_file','get_code_neighbors','search_similar_code','get_code_subgraph'})
EXEMPT_TOOLS=frozenset({'submit_patch','get_status'})
def charge_class(name,o):
 if name in EXEMPT_TOOLS:return 'exempt'
 if name not in CHARGED_TOOLS:return 'unknown_tool'
 if 'error' in o and 'status' not in o:return 'prevalidation'
 if o.get('error_type')=='BudgetExceeded':return 'budget_denied'
 if o.get('error_type')=='TimeoutExceeded' and 'Session time budget exhausted' in str(o.get('error_message','')):return 'session_time_denied'
 return 'charged'

def budget_trace(path):
 raw=path.read_text(encoding='utf-8');steps=json.loads(raw)['steps'];lines={int(m.group(1)):raw[:m.start()].count('\n')+1 for m in re.finditer(r'"step_id"\s*:\s*(\d+)',raw)}
 used=attempts=models=0;first=None;first_repo=None;uncertain=[];budget_denials=[];mutations=[];classes=collections.Counter()
 for s in steps:
  o=payload(s);sid=s['step_id'];calls=s.get('tool_calls') or []
  for c in calls:
   name=c.get('function_name');args=c.get('arguments') or {};cls=charge_class(name,o);classes[cls]+=1;exempt=cls=='exempt'
   denied=cls in ('budget_denied','session_time_denied');prevalidation=cls in ('prevalidation','unknown_tool')
   if denied:budget_denials.append({'step_id':sid,'line':lines[sid]})
   targets=[];success=False;kind=None
   if name in ('edit_file','write_file'):
    targets=[args.get('filepath')];success=o.get('status')=='ok';kind='file_tool'
   elif name=='run_command':
    cmd=args.get('command','');targets=shell_targets(cmd);detail=o.get('details') or {};code=o.get('exit_code',detail.get('exit_code'));success=code==0;kind='shell_literal_write'
    if re.search(r'write_text|write_bytes|\.write\(|sed\s+-i|apply_patch|git\s+apply|patch\s',cmd) and not targets:
     uncertain.append({'step_id':sid,'line':lines[sid]})
   if success and any(repo_path(t) for t in targets):
    event={'step_id':sid,'line':lines[sid],'kind':kind,'budget_calls_before':used,'tool_requests_before':attempts,'model_calls_before':models,'model_calls_through':models+(s.get('llm_call_count') or 0),'source_edit':any(source_path(t) for t in targets)}
    mutations.append(event)
    if first_repo is None:first_repo=event
    if first is None and event['source_edit']:first=event
   if not exempt:
    attempts+=1
    if not denied and not prevalidation:used+=1
  models+=s.get('llm_call_count') or 0
 return dict(first_source_edit=first,first_repo_edit=first_repo,mutation_events=mutations,unclassified_possible_shell_writes=uncertain,budget_denials=budget_denials,trace_budget_calls_estimate=used,trace_nonexempt_tool_requests=attempts,
   trace_call_classes=dict(sorted(classes.items())),
   calls_before_first_edit=first['budget_calls_before'] if first else None,
   tool_requests_before_first_edit=first['tool_requests_before'] if first else None,
   model_calls_before_first_edit=first['model_calls_before'] if first else None,
   no_detected_source_edit=first is None)

def load_export(root,results=None,expected=None,report=None,allow_incomplete=False,run_id=None,variants=None):
 root=Path(root);primary={};issues=[];sources=[]
 def selected(v):return not variants or v in variants or v.split('_')[0] in variants
 if results:
  for p in sorted(Path(results).glob('*/summary_shard*.json')):
   data=json.loads(p.read_text());v=data['variant']
   if not selected(v):continue
   cfg=data['eval_config'];sources.append({'path':str(p),'sha256':sha(p)})
   for r in data['rows']:
    key=(v,r['id'])
    if key in primary:raise ValueError('Duplicate summary task '+str(key))
    primary[key]=(r,cfg,p,data.get('shard'),data.get('seed'))
 for p in sorted(root.glob('*/*/meta.json')):
  m=json.loads(p.read_text());v=m['variant']
  if not selected(v):continue
  tid=m['task_id'];key=(v,tid)
  if p.parent.name!=tid or p.parent.parent.name!=v:raise ValueError('Metadata/path identity mismatch')
  r=m.get('row') or dict(id=tid,resolved=m['resolved'],seconds=m['wall_seconds'],tool_calls=m['tool_calls'],patch_chars=m['patch_chars'])
  if key in primary:
   sr=primary[key][0]
   for field in ['resolved','tool_calls','patch_chars','seconds']:
    if sr[field]!=r[field]:raise ValueError(f'Meta/summary mismatch {key} {field}')
  else:
   if results:raise ValueError('Export task absent from results '+str(key))
   primary[key]=(r,m['eval_config'],p,m.get('shard'),m.get('seed'))
 rows=[];counts=collections.Counter();totals=collections.Counter()
 for (v,tid),(r,cfg,source,shard,seed) in sorted(primary.items()):
  if type(r['resolved']) is not bool:raise ValueError('Nonboolean verdict')
  if not isinstance(r['tool_calls'],int) or r['tool_calls']<0:raise ValueError('Missing/invalid budget calls')
  if r['seconds']<0 or r['patch_chars']<0:raise ValueError('Negative result metric')
  counts[v.split('_')[0]]+=r['resolved'];totals[v.split('_')[0]]+=1
  d=root/v/tid;trace=d/'trace.json';meta=d/'meta.json';log=d/'agent.log'
  cap=cfg['max_tool_calls'];timecap=cfg['max_time_minutes']*60
  error=' '.join(str(r.get(k,'')) for k in ['error','r_error','r_error_message','r_failure_reason'])
  row=dict(run_id=run_id or root.name,variant=v,task_id=tid,seed=seed,shard=shard,resolved=r['resolved'],wall_seconds=r['seconds'],reported_tool_calls=r['tool_calls'],patch_chars=r['patch_chars'],empty_patch=r['patch_chars']==0,
    call_cap=cap,time_cap_seconds=timecap,at_call_cap=r['tool_calls']>=cap,at_time_cap=(r.get('agent_seconds') or r['seconds'])>=timecap,
    input_failure=bool(re.search(r'(?i)snapshot file not found',error)),
    session_timeout_reported=bool(re.search(r'(?i)session timeout|session time budget|exceeded.*(?:8\.0 min|time limit)',error)),
    result_agent_seconds=r.get('agent_seconds'),trace_path=str(trace),summary_path=str(source),summary_sha256=sha(source),agent_log_path=str(log),
    model_family='31B',trace_available=trace.exists(),meta_available=meta.exists(),agent_log_available=log.exists(),claims_rule='regex-v1')
  patch=d/'patch.diff';resultfile=d/'task_result.json'
  row['patch_file_available']=patch.exists();row['task_result_file_available']=resultfile.exists()
  if patch.exists():
   if len(patch.read_text(encoding='utf-8').strip())!=r['patch_chars']:raise ValueError('Patch length disagrees with summary '+str((v,tid)))
   row['patch_sha256']=sha(patch)
  if resultfile.exists():
   result=json.loads(resultfile.read_text(encoding='utf-8'))
   if type(result.get('resolved')) is not bool or result['resolved']!=r['resolved']:raise ValueError('TaskResult verdict mismatch/schema '+str((v,tid)))
   row['task_result_sha256']=sha(resultfile)
   if '_row' in result:
    for field in ['resolved','tool_calls','patch_chars']:
     if result['_row'][field]!=r[field]:raise ValueError('TaskResult row mismatch '+field)
  if trace.exists():
   t=json.loads(trace.read_text(encoding='utf-8'))
   if t.get('schema_version')!='ATIF-v1.7':raise ValueError('Unexpected ATIF version')
   ids=[s['step_id'] for s in t['steps']]
   if ids!=sorted(set(ids)):raise ValueError('Duplicate/unordered step IDs')
   if any('llm_call_count' not in s for s in t['steps'] if s.get('source')=='agent'):raise ValueError('Missing model-call count')
   row.update(parse_trace(trace));row.update(budget_trace(trace));row['budget_counter_matches']=row['trace_budget_calls_estimate']==row['reported_tool_calls']
  else:
   row.update({k:None for k in LABELS});row.update(first_source_edit=None,first_repo_edit=None,calls_before_first_edit=None,no_detected_source_edit=None)
  missing=[x.name for x in [meta,trace,log] if not x.exists()]
  if missing:issues.append({'variant':v,'task_id':tid,'missing':missing})
  rows.append(row)
 if not rows:raise ValueError('No result rows found')
 check={'n_rows':len(rows),'resolved':dict(counts),'n_per_variant':dict(totals),'traces':sum(r['trace_available'] for r in rows),'missing':issues,'summary_sources':sources,'run_id':run_id or root.name}
 if expected:
  target=json.loads(Path(expected).read_text())
  if ('resolved' in target and dict(counts)!=target['resolved']) or ('variants' in target and set(totals)!=set(target['variants'])) or any(n!=target['n_per_variant'] for n in totals.values()):raise ValueError(f'RESOLVED/COUNT MISMATCH: observed {dict(counts)}, N={dict(totals)}; expected {target}')
  check['expected_totals_match']=True
  sets=[{r['task_id'] for r in rows if r['variant']==v} for v in sorted({r['variant'] for r in rows})]
  if any(s!=sets[0] for s in sets):raise ValueError('Unpaired task sets')
 if report:
  txt=Path(report).read_text(encoding='utf-8')
  for short,count in counts.items():
   match=re.search(r'^\| '+re.escape(short)+r' [^\n]*?\|\s*\*\*(\d+)\*\*',txt,re.M)
   if not match or int(match.group(1))!=count:raise ValueError('G2_REPORT mismatch/missing result '+short)
  check['report_totals_match']=True;check['report_sha256']=sha(Path(report))
 check['complete']=not issues
 check['trace_budget_counter_mismatches']=[{'variant':r['variant'],'task_id':r['task_id'],'reported':r['reported_tool_calls'],'reconstructed':r['trace_budget_calls_estimate']} for r in rows if r['trace_available'] and not r['budget_counter_matches']]
 if check['trace_budget_counter_mismatches']:raise ValueError('Trace budget counter mismatch; do not use reconstructed first-edit calls: '+str(check['trace_budget_counter_mismatches']))
 if issues and not allow_incomplete:raise ValueError(f'INCOMPLETE EXPORT: {len(rows)} verdicts, {check["traces"]} traces; {len(issues)} rows missing required files. Use --allow-incomplete only for explicitly partial analysis.')
 return rows,check
