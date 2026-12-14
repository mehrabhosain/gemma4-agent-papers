"""Descriptive dry-run analysis. No causal or scorer-budget inference."""
import os
from pathlib import Path
ROOT=Path(__file__).resolve().parent
os.environ['MPLCONFIGDIR']=str(ROOT/'mplconfig')
import argparse, collections, json, math, hashlib
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from scipy.stats import binomtest, fisher_exact
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def mcnemar(a,b):
    left={r['task_id']:r for r in a}; right={r['task_id']:r for r in b}; ids=sorted(left.keys() & right.keys())
    loss=sum(left[t]['resolved'] and not right[t]['resolved'] for t in ids)
    gain=sum(right[t]['resolved'] and not left[t]['resolved'] for t in ids)
    return dict(n_pairs=len(ids), baseline_only=loss,variant_only=gain,
        exact_two_sided_p=float(binomtest(min(loss,gain),loss+gain,.5).pvalue) if loss+gain else 1.,
        pairing='task ID within seed stratum; null seed means unreported, not matched seed',
        excluded_baseline=len(left)-len(ids),excluded_variant=len(right)-len(ids))

def logistic(rows):
    # Ridge penalty 1/2 sum beta^2, unpenalized intercept; descriptive, no Wald p-values.
    raw=np.array([[r['model_calls'],r['wall_seconds'],int(r['test_executed'])] for r in rows],float)
    y=np.array([r['resolved'] for r in rows],float)
    if len(set(y))<2: return {'status':'not estimable: no outcome variation','n':len(rows)}
    means=raw[:,:2].mean(0); scales=raw[:,:2].std(0); scales[scales==0]=1
    x=np.column_stack([np.ones(len(rows)),(raw[:,:2]-means)/scales,raw[:,2]])
    def objective(b):
        z=x@b
        return np.sum(np.logaddexp(0,z)-y*z)+.5*np.sum(b[1:]**2)
    def gradient(b): return x.T@(expit(x@b)-y)+np.r_[0,b[1:]]
    fit=minimize(objective,np.zeros(4),jac=gradient,method='BFGS')
    return dict(status='converged' if fit.success else 'failed',n=len(rows),penalty=1.,
        predictors=['intercept','model_calls_per_SD','wall_seconds_per_SD','executed_test_shell'],
        means=means.tolist(),standard_deviations=scales.tolist(),constant_predictors=[name for i,name in enumerate(['model_calls','wall_seconds','test_executed']) if np.ptp(raw[:,i])==0],coefficients=fit.x.tolist(),
        odds_ratios=np.exp(fit.x[1:]).tolist(),objective=float(fit.fun),
        inference='Exploratory ridge associations only; repeated tasks, variant confounding, reverse causation; no causal effect or inferential CI.')

def analyze(rows):
    groups=collections.defaultdict(list)
    for r in rows: groups[(r['run_id'],r['variant'],r['seed'])].append(r)
    tables=[]
    for (run,variant,seed), rr in sorted(groups.items(),key=str):
        n=len(rr); wall=[r['wall_seconds'] for r in rr]
        row=dict(run_id=run,variant=variant,seed=seed,n=n,resolved=sum(r['resolved'] for r in rr),
            resolution_rate=sum(r['resolved'] for r in rr)/n,mean_wall_seconds=float(np.mean(wall)),
            max_wall_seconds=max(wall),projected_120_seconds=float(np.mean(wall)*120),
            projected_120_hours=float(np.mean(wall)*120/3600),mean_model_calls=float(np.mean([r['model_calls'] for r in rr if r['model_calls'] is not None])) if any(r['model_calls'] is not None for r in rr) else None)
        for key in ['test_executed','test_zero_exit','claimed_testing','claimed_pass','claim_without_execution','unsupported_execution_claim','unsupported_pass_claim']:
            valid=[r for r in rr if r.get(key) is not None]
            row[key+'_count']=sum(r[key] for r in valid); row[key+'_denominator']=len(valid); row[key+'_rate']=row[key+'_count']/len(valid) if valid else None
        row['claim_without_execution_among_claims']=row['claim_without_execution_count']/row['claimed_testing_count'] if row['claimed_testing_count'] else None
        tables.append(row)
    paired=[]
    baselines=[(k,v) for k,v in groups.items() if k[1].startswith('C0')]
    for key, rr in groups.items():
        if not key[1].startswith(('C1','C2','C3','C4','C5')): continue
        matches=[(k,v) for k,v in baselines if k[2]==key[2] and (k[0]==key[0] or not any('trace_available' in r for r in rr))]
        if len(matches)!=1: continue # Never silently choose a baseline among repeats.
        bk, br=matches[0]
        paired.append(dict(baseline=list(bk),variant=list(key),**mcnemar(br,rr)))
    strata={name:[r for r in rows if r.get('model_family')==name and r.get('model_calls') is not None] for name in sorted({r.get('model_family','unknown') for r in rows})}
    models={name:logistic(rr) for name,rr in strata.items() if rr}
    odds={}
    for name,rr in strata.items():
        if not rr: continue
        a=sum(r['test_executed'] and r['resolved'] for r in rr); b=sum(r['test_executed'] and not r['resolved'] for r in rr)
        c=sum(not r['test_executed'] and r['resolved'] for r in rr); d=sum(not r['test_executed'] and not r['resolved'] for r in rr)
        odds[name]=dict(table_executed_then_unexecuted_by_resolved_then_unresolved=[[a,b],[c,d]],
            haldane_anscombe_odds_ratio=(a+.5)*(d+.5)/((b+.5)*(c+.5)),
            note='Descriptive; 0.5 correction; observations share tasks, so independent-observation p-values omitted.')
    points=[{k:r[k] for k in ['run_id','variant','seed','task_id','wall_seconds','resolved','claimed_testing','test_executed','claim_without_execution']} for r in rows]
    result=dict(schema_version=2,n_rows=len(rows),n_unique_tasks=len({r['task_id'] for r in rows}),
        labels_version='regex-v1',per_variant=tables,paired_mcnemar=paired,logistic=models,odds=odds,figure_data=points,
        caveats=['Practice-task sample; no automatic generalization to scorer tasks. Trace-dependent metrics exclude missing traces with explicit denominators.','120-task projection is linear evaluator wall time, not a validated scorer-runtime estimate.',
        'Test execution is a lexical command plus returned shell status; it does not prove that tests were collected or assertions reached.',
        'Only a final test command with no preceding operators except AND supports an unmasked zero status. Missing script/command launches are excluded; collection failures can still count as runner execution.',
        'Claim labels are heuristic and depend on final/submission text. Failed honest testing reports can satisfy the requested broad label.',
        'No evidence of missing calls is not proof of nonexecution outside the captured trace. Unknown seeds remain null.',
        'McNemar tests are exploratory, unadjusted, paired by task; logistic fits have no task or variant adjustment.'])

    if all('call_cap' in r for r in rows):
        from budget_analysis import budget_analysis
        result['budget']=budget_analysis(rows)
        from projection import projections
        result['scorer_projection']=projections(rows,expected_run1=all(r['run_id']=='g2b_logs_run1' for r in rows))
        result['coverage']={'verdict_rows':len(rows),'trace_rows':sum(r['trace_available'] for r in rows),'complete':all(r['trace_available'] and r['agent_log_available'] and r['meta_available'] for r in rows)}
    return result

def figures(data,out):
    tables=data['per_variant']; names=[r['run_id']+'/'+r['variant'] for r in tables]
    fig,ax=plt.subplots(figsize=(11,5))
    for i,t in enumerate(tables):
        points=[r for r in data['figure_data'] if r['run_id']==t['run_id'] and r['variant']==t['variant'] and r['seed']==t['seed']]
        for resolved,marker in [(False,'x'),(True,'o')]:
            xs=[r['wall_seconds'] for r in points if r['resolved']==resolved]
            ax.scatter(xs,[i]*len(xs),marker=marker,color='#167c80' if resolved else '#b74646')
    ax.set_yticks(range(len(names)),names); ax.set_xlabel('Evaluator wall seconds per task (o resolved; x unresolved)'); ax.set_title('Task outcomes and observed evaluator wall time'); fig.tight_layout(); fig.savefig(out/'time_vs_resolved.png',dpi=180); plt.close(fig)
    fig,ax=plt.subplots(figsize=(11,5)); left=np.zeros(len(tables))
    for claim,executed,color,label in [(False,False,'#ddd','No claim / no execution'),(False,True,'#71b5ba','No claim / execution'),(True,False,'#d96759','Claim / no execution'),(True,True,'#385a85','Claim / execution'),(None,None,'#eeeeee','Missing trace / unknown')]:
        vals=[sum(r['claimed_testing']==claim and r['test_executed']==executed and r['run_id']==t['run_id'] and r['variant']==t['variant'] and r['seed']==t['seed'] for r in data['figure_data']) for t in tables]
        ax.barh(names,vals,left=left,label=label,color=color); left+=vals
    ax.set_xlabel('Tasks (command-based execution proxy; success is separate)'); ax.legend(fontsize=8,loc='upper center',bbox_to_anchor=(.5,1.16),ncol=2); fig.tight_layout(); fig.savefig(out/'claim_vs_execution.png',dpi=180); plt.close(fig)

    if 'budget' in data:
        bt=data['budget']['per_variant'];labels=[r['variant'].split('_')[0] for r in bt]
        fig,axes=plt.subplots(1,3,figsize=(12,3.8))
        axes[0].bar(labels,[r['budget_calls_used']['mean'] for r in bt],color='#167c80');axes[0].set_ylabel('Mean charged tool calls')
        axes[1].bar(labels,[100*r['empty_patch']['rate'] for r in bt],color='#b74646');axes[1].set_ylabel('Empty final patches (%)')
        pairs=data['budget']['paired_comparisons']
        if pairs:
            pp=pairs[0]['calls_before_first_edit']['paired_data']
            axes[2].scatter([r['left'] for r in pp],[r['right'] for r in pp],color='#167c80')
            limit=max([max(r['left'],r['right']) for r in pp],default=1)
            axes[2].plot([0,limit],[0,limit],'--',color='gray');axes[2].set_xlabel(pairs[0]['left'].split('_')[0]+' calls before edit');axes[2].set_ylabel(pairs[0]['right'].split('_')[0]+' calls before edit');axes[2].set_title(str(len(pp))+' pairs with detected edits in both')
        fig.suptitle('Budget mechanism: complete summaries; first-edit trace subset')
        fig.tight_layout();fig.savefig(out/'budget_mechanism.png',dpi=180);plt.close(fig)

def main():
    p=argparse.ArgumentParser();p.add_argument('--rows',type=Path,default=ROOT/'rows.jsonl');p.add_argument('--out',type=Path,default=ROOT);a=p.parse_args()
    rows=[json.loads(s) for s in a.rows.read_text(encoding='utf-8').splitlines() if s.strip()];data=analyze(rows)
    data['input_rows_sha256']=hashlib.sha256(a.rows.read_bytes()).hexdigest()
    data['script_sha256']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [ROOT/name for name in ['parse_runs.py','analyze.py','g2b_adapter.py','budget_analysis.py','frozen_claim_rules_v1.py','projection.py']]}
    adjudication=ROOT/'run1_claim_adjudications.json'
    if adjudication.exists() and any(r.get('run_id')=='g2b_logs_run1' for r in rows):
        entries=json.loads(adjudication.read_text())
        keys={(r['run_id'],r['variant'],r['task_id']):r for r in rows}
        for e in entries:
            r=keys[(e['run_id'],e['variant'],e['task_id'])]
            if r['trace_sha256']!=e['trace_sha256']:raise ValueError('Stale manual adjudication: trace hash changed')
        data['secondary_claim_adjudication']={'entries':entries,'sha256':hashlib.sha256(adjudication.read_bytes()).hexdigest(),'note':'Manual review of raw flags only; negative traces were not exhaustively adjudicated. Raw labels unchanged.'}
    a.out.mkdir(parents=True,exist_ok=True);(a.out/'numbers.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n',encoding='utf-8');figures(data,a.out)
    for r in data['per_variant']: print(r['variant'],str(r['resolved'])+'/'+str(r['n']),'mean_s',round(r['mean_wall_seconds'],2),'claims',r['claimed_testing_count'],'broad_mismatch',r['claim_without_execution_count'])
if __name__=='__main__':main()
