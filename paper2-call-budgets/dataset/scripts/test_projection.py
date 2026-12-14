import copy,json,unittest
from pathlib import Path
from projection import projections,project
from pooling import pool_runs
A=Path(__file__).resolve().parent
class ProjectionTests(unittest.TestCase):
 def fixture(self):return [json.loads(l) for l in (A/'run1/rows.jsonl').read_text().splitlines()]
 def test_run1_matches_reference(self):
  r=projections(self.fixture(),expected_run1=True)
  expected=json.loads(Path('I:/kqc_scratch/gemma4/agent2/g2b/analysis_r1.json').read_text())
  self.assertEqual({v['variant']:round(v['projected_hours'],2) for v in r['variants']},{v['variant']:v['proj_h_120'] for v in expected['variants']})
 def test_mismatch_fails(self):
  rows=self.fixture()
  for r in rows:
   if r['variant'].startswith('C2'):r['wall_seconds']*=2
  with self.assertRaisesRegex(ValueError,'PROJECTION MISMATCH'):projections(rows,expected_run1=True)
 def test_paired_ratio_and_degenerate_control(self):
  rows=[]
  for run in ['one','two']:
   for task,seconds in [('a',10),('b',40)]:
    for v,mul in [('C0',1),('C2',2)]:rows.append(dict(run_id=run,task_id=task,variant=v,wall_seconds=seconds*mul))
  result=projections(rows)
  for r in result['variants']:
   self.assertAlmostEqual(r['ci90_hours'][0],project(1 if r['variant']=='C0' else 2));self.assertAlmostEqual(r['ci90_hours'][0],r['ci90_hours'][1]);self.assertEqual(r['n_task_clusters'],2);self.assertEqual(r['n_task_run_pairs'],4)
 def test_unpaired_fails(self):
  with self.assertRaisesRegex(ValueError,'Unpaired'):projections(self.fixture()[:-1])
 def test_deterministic_resamples(self):self.assertEqual(projections(self.fixture()),projections(self.fixture()))
 def test_run3_never_pooled(self):
  rows=self.fixture();rows[0]['run_id']='run3'
  with self.assertRaisesRegex(ValueError,'Run 3'):pool_runs(rows)
 def test_pooled_tasks_not_overwritten(self):
  one=self.fixture();two=copy.deepcopy(one)
  for r in two:r['run_id']='run2'
  result=pool_runs(one+two)
  self.assertEqual(result['attempted']['n_rows'],400)
  self.assertEqual(result['attempted']['n_unique_tasks'],50)
  self.assertEqual(result['valid_setup']['n_rows'],392)
  self.assertEqual(len(result['excluded_setup_pairs']),2)
  self.assertEqual(result['scorer_projection']['variants'][0]['n_task_clusters'],50)
  self.assertEqual(result['scorer_projection']['variants'][0]['n_task_run_pairs'],100)
if __name__=='__main__':unittest.main()
