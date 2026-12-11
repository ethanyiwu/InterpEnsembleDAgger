"""Tables III-V of the paper: failure and query rates with confidence intervals, and paired tests
(run from the repository root):

  python paper/figures/src/dagger_stats.py   # -> paper/figures/src/dagger_stats.json + printout

Unit of analysis: the task. The three stream orders of one task share the same programs, so they
are not independent; we keep them together.
- F and Q per setting: 100 * failures (queries) / stream scenes per order, mean over orders
  (as in the tables); 95% CI from a cluster bootstrap that resamples tasks within the setting.
- Ours vs a baseline: per task, d = failures(ours) - failures(baseline), summed over the three
  orders. Two-sided exact sign-flip (paired permutation) test on the d's of a setting, and on the d's
  of all settings pooled; Holm correction over the three baselines. Ties (d = 0) carry no weight.
  With 5 tasks the smallest possible p is 2/32 = 0.0625, so per-setting tests of the 5-task
  settings cannot reach 0.05; the pooled test is the one we report.
"""
import collections
import itertools
import json
import os

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
METHODS = ["naive", "ensemble", "ask_first", "ens_interp"]
NAMES = {"naive": "Naive DAgger", "ensemble": "EnsembleDAgger", "ask_first": "AskFirst",
         "ens_interp": "InterpEnsembleDAgger"}
SETTINGS = [("LIBERO-Spatial", "libero_spatial"), ("LIBERO-10", "libero_10"), ("LIBERO-90", "libero_90"),
            ("Spatial × PRO", "libero_spatial_pro"), ("LIBERO-10 × PRO", "libero_10_pro"),
            ("LIBERO-Object", "libero_object"), ("CaP tabletop", "cap_tabletop")]
LLMS = {"gpt": "GPT-6.1", "claude": "Claude Opus 5.5"}


def load(llm, setting, method):
    """{task: {order: (failures, queries, stream scenes)}} from results/<llm>/<setting>/results.jsonl."""
    out = collections.defaultdict(dict)
    for r in map(json.loads, open(os.path.join(ROOT, "results", llm, setting, "results.jsonl"))):
        if r["method"] == method:
            out[r["task"]][r["order"]] = (r["failures"], r["expert_calls"], r["n_stream"])
    return dict(out)


def rates(data, tasks):
    """(F, Q) per 100 stream scenes: per order over the given tasks, then mean over orders."""
    orders = sorted({o for t in tasks for o in data[t]})
    v = np.array([[sum(data[t][o][i] for t in tasks) for i in range(3)] for o in orders], float)
    return tuple(np.mean(100 * v[:, :2] / v[:, 2:], axis=0))


def boot_ci(data, n_boot=10000, seed=0):
    rng = np.random.default_rng(seed)
    tasks = sorted(data)
    b = np.array([rates(data, list(rng.choice(tasks, len(tasks)))) for _ in range(n_boot)])
    return np.percentile(b, [2.5, 97.5], axis=0).T.tolist()  # [[F_lo, F_hi], [Q_lo, Q_hi]]


def sign_flip_p(d):
    """Two-sided exact paired permutation test of mean(d) = 0 (Monte Carlo above 20 nonzero d's)."""
    d = np.array([x for x in d if x != 0], float)
    if not len(d):
        return 1.0
    obs = abs(d.sum())
    if len(d) <= 20:
        signs = np.array(list(itertools.product([1, -1], repeat=len(d))))
        return float(np.mean(np.abs(signs @ d) >= obs - 1e-9))
    signs = np.random.default_rng(0).choice([1, -1], size=(200000, len(d)))
    return float((np.sum(np.abs(signs @ d) >= obs - 1e-9) + 1) / (len(signs) + 1))


def holm(ps):
    order = np.argsort(ps)
    adj, run = [0.0] * len(ps), 0.0
    for k, i in enumerate(order):
        run = max(run, min(1.0, (len(ps) - k) * ps[i]))
        adj[i] = run
    return adj


def analyse(llm):
    res = {"settings": {}}
    for title, setting in SETTINGS:
        data = {m: load(llm, setting, m) for m in METHODS}
        tasks = sorted(set.intersection(*(set(v) for v in data.values())))
        s = {"tasks": len(tasks)}
        for m in METHODS:
            dm = {t: data[m][t] for t in tasks}
            f, q = rates(dm, tasks)
            (flo, fhi), (qlo, qhi) = boot_ci(dm)
            s[m] = {"F": f, "F_ci": [flo, fhi], "Q": q, "Q_ci": [qlo, qhi]}
        for m in METHODS[:3]:
            d = [sum(data["ens_interp"][t][o][0] - data[m][t][o][0] for o in data[m][t]) for t in tasks]
            s[m]["d"] = d
            s[m]["vs_ours"] = {"better": sum(x < 0 for x in d), "worse": sum(x > 0 for x in d),
                               "tie": sum(x == 0 for x in d), "p": sign_flip_p(d)}
        res["settings"][title] = s
    # The x PRO settings reuse the base settings' programs on new scenes, so they are not independent
    # of them; "pooled_distinct" drops them (47 distinct tasks) as a robustness check.
    for key, keep in (("pooled", lambda t: True), ("pooled_distinct", lambda t: "PRO" not in t)):
        ds = {m: [x for t, s in res["settings"].items() if keep(t) for x in s[m]["d"]] for m in METHODS[:3]}
        ps = [sign_flip_p(ds[m]) for m in METHODS[:3]]
        res[key] = {}
        for m, p, pa in zip(METHODS[:3], ps, holm(ps)):
            d = ds[m]
            res[key][m] = {"tasks": len(d), "ours_better": sum(x < 0 for x in d), "ours_worse": sum(x > 0 for x in d),
                           "tie": sum(x == 0 for x in d), "failures_saved": -sum(d), "p": p, "p_holm": pa}
    return res


def show(name, res):
    print(f"== {name}")
    for title, s in res["settings"].items():
        cells = [f"{s[m]['F']:.1f} [{s[m]['F_ci'][0]:.1f},{s[m]['F_ci'][1]:.1f}] / {s[m]['Q']:.1f}" for m in METHODS]
        print(f"{title:16s} ({s['tasks']:2d} tasks) " + " | ".join(cells))
        print(" " * 28 + "  ".join(f"vs {NAMES[m]}: {s[m]['vs_ours']['better']}+/{s[m]['vs_ours']['worse']}-"
                                     f" p={s[m]['vs_ours']['p']:.3f}" for m in METHODS[:3]))
    for key in ("pooled", "pooled_distinct"):
        for m, p in res[key].items():
            print(f"{key} vs {NAMES[m]}: {p['tasks']} task-settings, ours better {p['ours_better']}, worse "
                  f"{p['ours_worse']}, tie {p['tie']}, failures saved {p['failures_saved']}, p={p['p']:.2g}, "
                  f"Holm p={p['p_holm']:.2g}")


if __name__ == "__main__":
    out = {}
    for llm, name in LLMS.items():
        out[llm] = analyse(llm)
        show(name, out[llm])
    json.dump(out, open(os.path.join(os.path.dirname(__file__), "dagger_stats.json"), "w"), indent=1)
