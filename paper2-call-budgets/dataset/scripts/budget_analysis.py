"""Summary-complete budget results; trace-dependent metrics have explicit coverage."""
import collections,json
import numpy as np
from scipy.stats import binomtest

def describe(values):
 vals=[float(v) for v in values if v is not None]
 return dict(n=len(vals),mean=float(np.mean(vals)) if vals else None,median=float(np.median(vals)) if vals else None,max=max(vals) if vals else None)
def conditional(rows,key):
 out={}
 for value in (True,False):
  rr=[r for r in rows if r.get(key) is value];n=len(rr);res=sum(r['resolved'] for r in rr)
  out[str(value).lower()]=dict(n=n,resolved=res,rate=res/n if n else None)
 return out

def binary_pair(left,right,key):
 ids=sorted(set(left)&set(right));ids=[i for i in ids if left[i].get(key) is not None and right[i].get(key) is not None]
 up=sum(not left[i][key] and right[i][key] for i in ids);down=sum(left[i][key] and not right[i][key] for i in ids)
 return dict(n_pairs=len(ids),right_only=up,left_only=down,right_minus_left_rate=(up-down)/len(ids) if ids else None,exact_two_sided_p=float(binomtest(up,up+down,.5).pvalue) if up+down else 1.)

def numeric_pair(left,right,key):
 ids=sorted(set(left)&set(right));ids=[i for i in ids if left[i].get(key) is not None and right[i].get(key) is not None]
 delta=np.array([right[i][key]-left[i][key] for i in ids],float);pos=int(sum(delta>0));neg=int(sum(delta<0))
 rng=np.random.default_rng(20261110)
 ci=np.quantile(np.mean(rng.choice(delta,size=(10000,len(delta)),replace=True),axis=1),[.025,.975]).tolist() if len(delta) else None
 return dict(n_pairs=len(ids),delta_right_minus_left=describe(delta),positive=pos,negative=neg,tied=int(sum(delta==0)),exact_sign_p=float(binomtest(pos,pos+neg,.5).pvalue) if pos+neg else 1.,paired_bootstrap_mean_95pct_ci=ci,bootstrap_seed=20261110,bootstrap_resamples=10000,
 paired_data=[dict(task_id=i,left=left[i][key],right=right[i][key],delta=right[i][key]-left[i][key]) for i in ids])

def budget_analysis(rows):
 groups=collections.defaultdict(list)
 for r in rows:groups[(r['run_id'],r['variant'],r['seed'])].append(r)
 tables=[]
 for (run,var,seed),rr in sorted(groups.items(),key=str):
  tr=[r for r in rr if r['trace_available']];n=len(rr)
  row=dict(run_id=run,variant=var,seed=seed,n=n,trace_n=len(tr),call_cap=sorted({r['call_cap'] for r in rr}),time_cap_seconds=sorted({r['time_cap_seconds'] for r in rr}),budget_calls_used=describe([r['reported_tool_calls'] for r in rr]),model_calls=describe([r['model_calls'] for r in tr]),calls_before_first_source_edit=describe([r['calls_before_first_edit'] for r in tr]),tool_requests_before_first_source_edit=describe([r['tool_requests_before_first_edit'] for r in tr]),model_calls_before_first_source_edit=describe([r['model_calls_before_first_edit'] for r in tr]),trace_budget_counter_matches=sum(r['budget_counter_matches'] for r in tr))
  for key in ['at_call_cap','at_time_cap','session_timeout_reported','empty_patch']:
   count=sum(r[key] for r in rr);row[key]=dict(count=count,n=n,rate=count/n)
  row['no_detected_source_edit']=dict(count=sum(r['no_detected_source_edit'] for r in tr),n=len(tr),rate=sum(r['no_detected_source_edit'] for r in tr)/len(tr) if tr else None)
  row['resolve_conditional_on_call_cap']=conditional(rr,'at_call_cap');row['resolve_conditional_on_time_cap']=conditional(rr,'at_time_cap')
  row['resolve_conditional_on_reported_timeout']=conditional(rr,'session_timeout_reported')
  row['cap_overlap']={name:sum(bool(r['at_call_cap'])==c and bool(r['at_time_cap'])==t for r in rr) for name,c,t in [('both',True,True),('call_only',True,False),('time_only',False,True),('neither',False,False)]}
  tables.append(row)
 comparisons=[]
 for (run,var,seed),rr in groups.items():
  if var.split('_')[0] not in ('C3','C5'):continue
  desired='C2' if var.startswith('C3') else 'C0_g2c'
  matches=[(k,v) for k,v in groups.items() if k[0]==run and k[2]==seed and k[1].startswith(desired)]
  if len(matches)!=1:continue
  k,ll=matches[0];left={r['task_id']:r for r in ll};right={r['task_id']:r for r in rr}
  pair=dict(left=k[1],right=var,run_id=run,seed=seed)
  for key in ['empty_patch','resolved','at_call_cap','at_time_cap','no_detected_source_edit']:pair[key]=binary_pair(left,right,key)
  for key in ['calls_before_first_edit','tool_requests_before_first_edit','model_calls_before_first_edit','reported_tool_calls']:pair[key]=numeric_pair(left,right,key)
  # Censored sensitivity: total used calls when no edit is observed, not imputed first-edit time.
  for data in (left,right):
   for r in data.values():r['observed_preedit_expenditure']=r['calls_before_first_edit'] if r.get('calls_before_first_edit') is not None else r['reported_tool_calls'] if r['trace_available'] else None
  pair['observed_preedit_expenditure']=numeric_pair(left,right,'observed_preedit_expenditure')
  pair['interpretation']='First-edit pairs include only traces with a detected successful source edit in BOTH arms. No-edit runs are censored, not zero. Sensitivity measures observed expenditure before editing or termination. Trace availability may select the sample. Sign tests and bootstrap are exploratory; no causal mediation claim.'
  comparisons.append(pair)
 return dict(per_variant=tables,paired_comparisons=comparisons,definitions={'call_cap':'Final reported charged tool calls >= configured max_tool_calls; not a model-call cap or proof the cap caused termination.','time_cap':'Recorded result agent_seconds (wall_seconds fallback) >= configured max_time_minutes*60; distinguish explicit session_timeout_reported. A final step may overrun.','first_edit':'First successful source-path edit/write or recognized shell mutation. Excludes test/repro/check paths; records repo edits separately. Charged calls reconstructed by excluding submit/status, BudgetExceeded and pre-tool argument validation failures; compared to final budget counter.','empty_patch':'Summary patch_chars == 0 (stripped final patch). Patch files not required; no patch content exported.'})
