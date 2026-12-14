"""Anchored scorer-time projection; paired task-cluster bootstrap."""
import collections,hashlib,json
from pathlib import Path
import numpy as np
PARAMS=dict(anchor_seconds=233.6,hidden_tasks=120,per_task_overhead_seconds=60,startup_seconds=600,threshold_hours=10.5,resamples=4000,seed=20261110,ci_level=.90)
def project(ratio):return (120*(233.6*ratio+60)+600)/3600

def projections(rows,control=None,expected_run1=False):
 by=collections.defaultdict(dict)
 for r in rows:
  key=(r['run_id'],r['task_id'])
  if key in by[r['variant']]:raise ValueError('Duplicate run/task in projection')
  by[r['variant']][key]=float(r['wall_seconds'])
 controls=[v for v in by if v.startswith('C0')]
 if control is None:
  if len(controls)!=1:raise ValueError('Projection requires one explicit concurrent control')
  control=controls[0]
 if control not in by:raise ValueError('Missing concurrent control')
 keys=sorted(by[control]);tasks=sorted({t for _,t in keys})
 if any(set(by[v])!=set(keys) for v in by):raise ValueError('Unpaired projection task/run sets')
 runs=sorted({r for r,_ in keys})
 if any({t for rr,t in keys if rr==run}!=set(tasks) for run in runs):raise ValueError('Pooling requires the same complete task set in each run')
 values={v:np.array([[by[v][(run,t)] for run in runs] for t in tasks]) for v in by}
 if any(not np.isfinite(x).all() or np.any(x<0) for x in values.values()):raise ValueError('Invalid duration in projection')
 if values[control].mean()<=0:raise ValueError('Zero control mean')
 rng=np.random.default_rng(PARAMS['seed']);indices=rng.integers(0,len(tasks),size=(4000,len(tasks)))
 base=values[control];bsbase=base[indices].mean(axis=(1,2));out=[]
 if np.any(bsbase<=0):raise ValueError('Zero bootstrap control mean')
 for v in sorted(by):
  a=values[v];point=float(project(a.mean()/base.mean()));samples=project(a[indices].mean(axis=(1,2))/bsbase)
  out.append(dict(variant=v,control=control,runs=runs,n_task_run_pairs=len(keys),n_task_clusters=len(tasks),mean_seconds=float(a.mean()),control_mean_seconds=float(base.mean()),projected_hours=point,ci90_hours=np.quantile(samples,[.05,.95]).tolist(),probability_over_10_5=float(np.mean(samples>10.5)),bootstrap_mc_se=float(np.sqrt(np.mean(samples>10.5)*(1-np.mean(samples>10.5))/4000))))
 if expected_run1:
  expected={'C0':9.95,'C2':10.91,'C3':10.54,'C4':10.46}
  actual={r['variant'].split('_')[0]:round(r['projected_hours'],2) for r in out}
  if actual!=expected:raise ValueError(f'RUN1 PROJECTION MISMATCH: {actual} != {expected}')
 return dict(parameters=PARAMS,control=control,variants=out,expected_run1_match=True if expected_run1 else None,
  method='Ratio of matched mean evaluator wall times. 4000 task-cluster resamples; identical sampled tasks used for every variant and all repeated runs. 5th/95th percentile interval; exceedance is bootstrap frequency, not calibrated future-runtime probability.',
  limitations='Fixed anchor and overhead uncertainty omitted. Assumes relative A100 slowdown transfers to scorer. C0 interval is degenerate by construction; not zero real-world runtime uncertainty.')
