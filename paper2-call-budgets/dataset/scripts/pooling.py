"""Keep repeated runs separate; pool only paired task/run observations.
No Run 3 row is admitted to the Run 1+2 pool.
"""
import copy,collections
import numpy as np
from scipy.stats import binomtest
from analyze import analyze
from projection import projections

def pool_runs(rows):
 originals=copy.deepcopy(rows)
 if any(r['run_id'] not in ('g2b_logs_run1','run2') for r in rows):raise ValueError('Run 3 cannot enter the Run 1+2 pool')
 if {r['run_id'] for r in rows}!={'g2b_logs_run1','run2'}:raise ValueError('Pool requires both runs')
 for variant in {r['variant'] for r in rows}:
  protocols={(r['call_cap'],r['time_cap_seconds']) for r in rows if r['variant']==variant}
  models={r.get('model_family') for r in rows if r['variant']==variant and r.get('model_family') not in (None,'unknown')}
  if len(models)>1:raise ValueError('Model family changed across repeats: '+variant)
  if len(protocols)!=1:raise ValueError('Protocol changed across repeats: '+variant)
 grouped=collections.defaultdict(list)
 for r in rows:grouped[(r['run_id'],r['task_id'])].append(r)
 variants={r['variant'] for r in rows}
 if any({r['variant'] for r in rr}!=variants for rr in grouped.values()):raise ValueError('Unpaired pooled run/task')
 bad={k for k,rr in grouped.items() if any(r.get('input_failure',False) for r in rr)}
 valid=[r for r in rows if (r['run_id'],r['task_id']) not in bad]
 def aggregate(source):
  # Preserve run/task identity instead of overwriting repetitions keyed by task alone.
  clone=copy.deepcopy(source)
  for r in clone:r['task_id']=r['run_id']+'::'+r['task_id'];r['run_id']='pooled_run1_run2';r['seed']=None
  result=analyze(clone)
  result.pop('scorer_projection',None)
  result['n_unique_tasks']=len({r['task_id'] for r in source})
  result['pooling_note']='Rows paired by original run and task. Naive pooled exact tests are descriptive only: task repeats are dependent. Use task-cluster inference below.'
  return result
 result={'attempted':aggregate(rows),'valid_setup':aggregate(valid),'excluded_setup_pairs':[dict(run_id=r,task_id=t) for r,t in sorted(bad)],'scorer_projection':projections(originals)}
 left={ (r['run_id'],r['task_id']):r for r in valid if r['variant'].startswith('C2_')};right={(r['run_id'],r['task_id']):r for r in valid if r['variant'].startswith('C3_')}
 clusters={}
 for metric in ['empty_patch','resolved','reported_tool_calls','calls_before_first_edit']:
  deltas=collections.defaultdict(list)
  for key in sorted(left.keys()&right.keys()):
   a=left[key].get(metric);b=right[key].get(metric)
   if a is not None and b is not None:deltas[key[1]].append(float(b)-float(a))
  x=np.array([np.mean(vals) for _,vals in sorted(deltas.items())]);pos=int(sum(x>0));neg=int(sum(x<0))
  rng=np.random.default_rng(20261110)
  clusters[metric]=dict(n_task_clusters=len(x),n_task_run_pairs=sum(map(len,deltas.values())),mean_task_delta=float(x.mean()) if len(x) else None,positive=pos,negative=neg,ties=int(sum(x==0)),exact_cluster_sign_p=float(binomtest(pos,pos+neg,.5).pvalue) if pos+neg else 1.,ci95_mean_task_delta=np.quantile(rng.choice(x,size=(4000,len(x))).mean(1),[.025,.975]).tolist() if len(x) else None)
 result['task_cluster_C3_minus_C2']=clusters
 return result
