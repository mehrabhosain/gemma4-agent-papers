"""Run the analysis unit tests that do not need the private raw logs.

  python run_offline_tests.py --pre precomputed

test_pipeline.py, test_projection.py and test_run1.py are the analysis test files, copied unchanged. A few of their tests
read the private raw agent logs (competition material, not released) or the Paper 1 dry-run logs; those are skipped here
by name and listed in the output. test_projection's fixture reads run1/rows.jsonl next to the test file; it is pointed at
the released precomputed/run1/rows.jsonl instead. Everything else runs as written, including the frozen-claim-rule
SHA-256 check and the synthetic-trace tests of the claim detector and the charged-call rule.
"""
import argparse, sys, unittest
from pathlib import Path

NEEDS_RAW_LOGS = {
    "test_pipeline.ParserTests.test_handchecked_rows": "reads the Paper 1 dry-run traces",
    "test_pipeline.ParserTests.test_real_fixture": "reads the Paper 1 dry-run traces",
    "test_projection.ProjectionTests.test_run1_matches_reference": "reads the original Run 1 analysis output on the private scratch disk (the Run 1 point projections are still hard-checked inside projection.py)",
    "test_run1.Run1Tests.test_fastapi_14455_run2_c0_is_28": "reads a raw Run 2 trace",
    "test_run1.Run1Tests.test_trace_recount_matches_harness_all_runs": "reads all raw traces",
    "test_run1.Run1Tests.test_summary_totals_and_missing_export": "reads the raw Run 1 export",
    "test_run1.Run1Tests.test_wrong_expected_counts_fail": "reads the raw Run 1 export",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pre", type=Path, default=Path("precomputed"))
    a = ap.parse_args()
    import test_pipeline, test_projection, test_run1
    test_projection.A = a.pre.resolve()  # fixture: <A>/run1/rows.jsonl
    suite = unittest.TestSuite()
    skipped = []
    for mod in (test_pipeline, test_projection, test_run1):
        for case in unittest.defaultTestLoader.loadTestsFromModule(mod):
            for t in case:
                if t.id() in NEEDS_RAW_LOGS:
                    skipped.append(t.id())
                else:
                    suite.addTest(t)
    result = unittest.TextTestRunner(verbosity=1, stream=sys.stdout).run(suite)
    for s in skipped:
        print(f"skipped (needs raw logs, not released): {s}: {NEEDS_RAW_LOGS[s]}")
    print(f"offline tests: {result.testsRun} run, {len(result.failures) + len(result.errors)} failed, {len(skipped)} skipped")
    sys.exit(0 if result.wasSuccessful() else 1)


if __name__ == "__main__":
    main()
