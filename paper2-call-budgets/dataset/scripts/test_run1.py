import hashlib,json,tempfile,unittest
from pathlib import Path
from g2b_adapter import load_export,budget_trace,source_path,shell_targets
from budget_analysis import binary_pair,numeric_pair
ROOT=Path(__file__).resolve().parent
class Run1Tests(unittest.TestCase):
 def test_frozen_rule_hash(self):
  freeze=json.loads((ROOT/'claim_rule_freeze.json').read_text())
  self.assertEqual(hashlib.sha256((ROOT/freeze['file']).read_bytes()).hexdigest(),freeze['sha256'])
 def test_source_paths(self):
  self.assertTrue(source_path('pkg/impl.py'));self.assertTrue(source_path('/workspace/docs_src/main.py'))
  for p in ['/tmp/repro.py','tests/test_impl.py','reproduce.py']:self.assertFalse(source_path(p))
 def test_literal_shell_write(self):
  self.assertEqual(shell_targets('python -c "open(\'pkg/impl.py\', \'w\').write(\'x\')"'),['pkg/impl.py'])
 def test_budget_denials_and_validation_not_edits(self):
  steps=[]
  for i,(name,o) in enumerate([('read_file',{'status':'ok'}),('edit_file',{'error':'missing args'}),('edit_file',{'status':'error','error_type':'FileEditError'}),('edit_file',{'status':'ok'}),('edit_file',{'status':'error','error_type':'BudgetExceeded'}),('submit_patch',{'status':'ok'})],1):
   steps.append(dict(step_id=i,source='agent',llm_call_count=1,tool_calls=[dict(function_name=name,arguments={'filepath':'pkg/impl.py'})],observation={'content':json.dumps(o)}))
  with tempfile.TemporaryDirectory(dir=ROOT) as d:
   p=Path(d)/'trace.json';p.write_text(json.dumps({'steps':steps},indent=2));r=budget_trace(p)
  self.assertEqual(r['calls_before_first_edit'],2);self.assertEqual(r['tool_requests_before_first_edit'],3);self.assertEqual(r['trace_budget_calls_estimate'],3)
 def test_charged_call_rule_edge_cases(self):
  # swegemma 0.2.11: unknown tools and session-time refusals are not charged; a command that hits its own timeout is charged.
  cases=[('read_file',{'status':'ok'}),
         ('grep_search',{'status':'error','error_type':'ValueError','error':"Tool 'grep_search' not found."}),
         ('run_command',{'status':'error','error_type':'TimeoutExceeded','error_message':'Command timed out after 240 seconds'}),
         ('read_file',{'status':'error','error_type':'TimeoutExceeded','error_message':'Session time budget exhausted (8 minutes)'}),
         ('edit_file',{'error':'Invoking `edit_file()` failed as the following mandatory input parameters are not present'}),
         ('get_status',{'status':'ok'}),
         ('edit_file',{'status':'ok'})]
  steps=[dict(step_id=i,source='agent',llm_call_count=1,tool_calls=[dict(function_name=n,arguments={'filepath':'pkg/impl.py','command':'python3 /tmp/x.py'})],observation={'content':json.dumps(o)}) for i,(n,o) in enumerate(cases,1)]
  with tempfile.TemporaryDirectory(dir=ROOT) as d:
   p=Path(d)/'trace.json';p.write_text(json.dumps({'steps':steps},indent=2));r=budget_trace(p)
  self.assertEqual(r['trace_budget_calls_estimate'],3)  # read_file, the timed-out command, the final edit
  self.assertEqual(r['trace_call_classes'],{'charged':3,'exempt':1,'prevalidation':1,'session_time_denied':1,'unknown_tool':1})
  self.assertEqual(r['calls_before_first_edit'],2)
 def test_fastapi_14455_run2_c0_is_28(self):
  p=Path('I:/kqc_scratch/gemma4/g2b_logs/C0_idris_v24_31b/fastapi_14455/trace.json')
  if not p.exists():self.skipTest('Run 2 export not present')
  r=budget_trace(p);self.assertEqual(r['trace_budget_calls_estimate'],28);self.assertEqual(r['trace_call_classes'].get('unknown_tool'),1)
 def test_trace_recount_matches_harness_all_runs(self):
  # Run 1 (partial, 80 traces), Run 2 (200) and Run 3 (C5 + C0_g2c, 100): zero mismatches against the harness counter in meta.json.
  roots={'run1':(Path('I:/kqc_scratch/gemma4/g2b_logs_run1'),None),
         'run2':(Path('I:/kqc_scratch/gemma4/g2b_logs'),{'C0_idris_v24_31b','C2_calls40_31b','C3_evidence_calls40_31b','C4_small_results_31b'}),
         'run3':(Path('I:/kqc_scratch/gemma4/g2b_logs'),{'C5','C0_g2c'})}
  checked={};mismatches=[]
  for run,(root,keep) in roots.items():
   n=0
   for meta in sorted(root.glob('*/*/meta.json')):
    if keep and meta.parent.parent.name not in keep:continue
    trace=meta.parent/'trace.json'
    if not trace.exists():continue
    reported=json.loads(meta.read_text())['tool_calls'];got=budget_trace(trace)['trace_budget_calls_estimate'];n+=1
    if got!=reported:mismatches.append((run,meta.parent.parent.name,meta.parent.name,reported,got))
   checked[run]=n
  if not any(checked.values()):self.skipTest('No exports present')
  self.assertEqual(mismatches,[])
  if checked['run1']:self.assertEqual(checked['run1'],80)
  if checked['run2']:self.assertEqual(checked['run2'],200)
  if checked['run3']:self.assertEqual(checked['run3'],100)
 def test_paired_empty_patches(self):
  left={str(i):{'empty_patch':i<4} for i in range(50)};right={str(i):{'empty_patch':4<=i<12} for i in range(50)}
  r=binary_pair(left,right,'empty_patch');self.assertEqual(r['right_only'],8);self.assertEqual(r['left_only'],4);self.assertAlmostEqual(r['exact_two_sided_p'],.3876953125)
 def test_missing_first_edit_not_zero(self):
  r=numeric_pair({'a':{'x':None},'b':{'x':2}},{'a':{'x':4},'b':{'x':5}},'x');self.assertEqual(r['n_pairs'],1);self.assertEqual(r['delta_right_minus_left']['mean'],3)
 def test_summary_totals_and_missing_export(self):
  rows,audit=load_export(Path('I:/kqc_scratch/gemma4/g2b_logs_run1'),Path('I:/kqc_scratch/gemma4/agent2/g2b/results'),ROOT/'run1_expected.json',ROOT.parent.parent/'gemma4-agent-paper/notes/agent2/G2_REPORT.md',True)
  self.assertEqual(len(rows),200);self.assertTrue(audit['expected_totals_match']);self.assertTrue(audit['report_totals_match'])
  if not audit['complete']:
   with self.assertRaisesRegex(ValueError,'INCOMPLETE EXPORT'):load_export(Path('I:/kqc_scratch/gemma4/g2b_logs_run1'),Path('I:/kqc_scratch/gemma4/agent2/g2b/results'),ROOT/'run1_expected.json')
 def test_future_c5_layout_without_code_change(self):
  from budget_analysis import budget_analysis
  with tempfile.TemporaryDirectory(dir=ROOT) as d:
   root=Path(d)
   for v in ['C5','C0_g2c']:
    td=root/v/'synthetic_task';td.mkdir(parents=True)
    meta=dict(variant=v,task_id='synthetic_task',resolved=False,wall_seconds=2.,tool_calls=1,patch_chars=1,eval_config={'max_tool_calls':40,'max_time_minutes':8})
    (td/'meta.json').write_text(json.dumps(meta));(td/'agent.log').write_text('synthetic log')
    (td/'patch.diff').write_text('x');(td/'task_result.json').write_text(json.dumps({'resolved':False,'private_verification_output':'DO_NOT_EXPORT'}))
    step=dict(step_id=1,source='agent',message='',model_name='gemma-4-31b',llm_call_count=1,tool_calls=[dict(function_name='edit_file',arguments={'filepath':'pkg/main.py'})],observation={'content':json.dumps({'status':'ok'})},extra={'event_type':'thinking','author':'agent','elapsed_s':1})
    (td/'trace.json').write_text(json.dumps({'schema_version':'ATIF-v1.7','steps':[step]},indent=2))
   rows,audit=load_export(root,variants=['C5','C0_g2c'])
   self.assertTrue(audit['complete']);self.assertEqual(len(rows),2)
   self.assertNotIn('DO_NOT_EXPORT',json.dumps(rows));self.assertTrue(all(r['patch_file_available'] for r in rows))
   self.assertEqual(budget_analysis(rows)['paired_comparisons'][0]['right'],'C5')
 def test_wrong_expected_counts_fail(self):
  with tempfile.TemporaryDirectory(dir=ROOT) as d:
   p=Path(d)/'expected.json';p.write_text(json.dumps({'n_per_variant':50,'resolved':{'C0':999}}))
   with self.assertRaisesRegex(ValueError,'MISMATCH'):load_export(Path('I:/kqc_scratch/gemma4/g2b_logs_run1'),Path('I:/kqc_scratch/gemma4/agent2/g2b/results'),p,allow_incomplete=True)
if __name__=='__main__':unittest.main()
