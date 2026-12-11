"""The released data reproduces the paper's numbers. Run from the repository root: python -m pytest tests -q"""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "paper", "figures", "src"))

import collapse  # noqa: E402
import dagger_stats  # noqa: E402


def test_table_iii_failure_rates():
    s = dagger_stats.analyse("gpt")["settings"]
    got = {t: [round(s[t][m]["F"], 1) for m in dagger_stats.METHODS] for t in s}
    assert got["LIBERO-90"] == [18.8, 2.4, 1.9, 0.1]
    assert got["LIBERO-Object"] == [9.4, 0.8, 1.2, 0.2]
    assert got["CaP tabletop"] == [8.3, 1.0, 0.5, 0.0]


def test_table_iv_failure_rates():
    s = dagger_stats.analyse("claude")["settings"]
    assert [round(s["LIBERO-10"][m]["F"], 1) for m in dagger_stats.METHODS] == [21.7, 1.5, 0.9, 0.1]


def test_table_v_pooled_tests():
    p = dagger_stats.analyse("gpt")["pooled"]
    assert (p["ensemble"]["ours_better"], p["ensemble"]["ours_worse"]) == (25, 1)
    assert all(p[m]["p_holm"] < 1e-3 for m in ("naive", "ensemble", "ask_first"))


def test_table_ii_collapse():
    exp = os.path.join(ROOT, "data", "gpt", "libero_90")
    scenes = [json.loads(l) for l in open(os.path.join(exp, "scenes.jsonl"))]
    wrong, same, n = collapse.task_stats(exp, 65, scenes)
    assert wrong and same == n == 10          # Fig. 1: P and all ten samples take the robot's left


def test_deployment_loop_runs_without_llm(tmp_path):
    out = tmp_path / "out"
    subprocess.run([sys.executable, "dagger_real.py", "--exp", os.path.join(ROOT, "data", "gpt", "cap_tabletop"),
                    "--methods", "ensemble,ens_interp,ask_first", "--orders", "0", "--no-synth", "--fail-feedback",
                    "--out", str(out)], cwd=os.path.join(ROOT, "icd"), check=True, capture_output=True)
    rows = [json.loads(l) for l in open(out / "results.jsonl")]
    assert len(rows) == 3 * 13 and all(r["llm_program_calls"] == 0 for r in rows)
