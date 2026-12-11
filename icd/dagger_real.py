"""Interactive deployment of LLM-written programs: Naive DAgger, EnsembleDAgger, AskFirst and
InterpEnsembleDAgger (Algorithm 1 of the paper).

Everything the methods see comes from replaying real programs on recorded scenes (replay.py);
every repair and every synthesized program is a real LLM call. The expert is an oracle that
demonstrates the scene's correct actions.

Per task and stream order (numpy.random.default_rng([order, task])): the first 70% of the test
scenes are the deployment stream, the remaining 30% are held out. The learner starts as P.
Metrics per (method, task, order): deployment failures, expert calls (queries), LLM program calls,
held-out error of the final learner.

Methods
  name        program pool                      when the robot asks
  naive       P only                            never; after a failure the LLM rewrites the learner
                                                from the failure report, kept if its validation
                                                accuracy does not drop (fail-then-repair)
  ensemble    P + 5 sampled + 5 rewrites        when the ensemble members' plans differ
  ens_interp  ensemble pool + one program per   when the ensemble members' plans differ
              listed interpretation             (InterpEnsembleDAgger, ours)
  ask_first   the program of the interpretation once, before deployment; then like ensemble
              the user picks                    on that single program

Ensemble members are the programs whose agreement with the records (expert labels, and with
--fail-feedback the failures the environment reported) is within 10% of the records of the best
program. When no program agrees with every record, the LLM writes one from the labelled scenes and
the failures (DAgger's aggregation step) and it joins the pool.

  python dagger_real.py --exp ../data/gpt/libero_90 --methods naive,ensemble,ens_interp,ask_first \\
      --fail-feedback --out ../results/gpt/libero_90
"""
import argparse
import json
import os
import threading
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np

import replay
from gen_programs import API_DOC
from generate import call_llm, extract_code


def llm(prompt, model, tries=10):
    for i in range(tries):
        try:
            return call_llm(prompt, model, timeout=600)
        except Exception as e:  # noqa: BLE001  (CLI hiccup / usage limit: back off and retry, ~45 min in all)
            if i == tries - 1:
                raise
            print(f"llm call failed ({type(e).__name__}: {str(getattr(e, 'stderr', '') or e)[-200:]}); "
                  f"retry {i + 1}/{tries - 1}", flush=True)
            time.sleep(min(60 * (i + 1), 600))
_lock = threading.Lock()


def run(program, scene):
    """(outcome key, correct, raw actions, status, err, trace) of a program on a scene."""
    tr, st, err, ok, raw = replay.replay_one(program, scene, want_raw=True)
    return json.dumps(tr) + "|" + st, ok, raw, st, err, tr


# ------------------------------------------------------------------ one task

class Task:
    def __init__(self, exp, task, scenes, manifest, pool):
        self.task, self.exp = task, exp
        self.scenes = {s["scene_id"]: s for s in scenes if s["task"] == task}
        progs = [m for m in manifest if m["task"] == task and m["role"] in ("P", "candidate")]
        if pool == "no_interp":
            progs = [m for m in progs if m["prompt"] != "interpretation"]
        self.paths = [m["program"] for m in progs]
        self.interp = {m["program"] for m in progs if m["prompt"] == "interpretation"}
        self.P = next(m["program"] for m in progs if m["role"] == "P")
        self.fn = {p: replay.load_program(os.path.join(exp, p)) for p in self.paths}
        self.val = [s for s, v in self.scenes.items() if v["split"] == "val"]
        self.test = sorted(s for s, v in self.scenes.items() if v["split"] == "test")
        self.out = {(p, s): run(self.fn[p], sc) for p in self.paths for s, sc in self.scenes.items()}

    def o(self, p, s):
        return self.out[(p, s)]


def stream_ids(T, order):
    ids = list(T.test)
    np.random.default_rng([order, T.task]).shuffle(ids)
    k = int(round(0.7 * len(ids)))
    return ids[:k], ids[k:]


def held_err(T, decide, held):
    return float(np.mean([not decide(s) for s in held])) if held else float("nan")


def truth_key(scene):
    return json.dumps(replay.canonical(scene["correct"])) + "|completed"


# ------------------------------------------------------------------ prompts

SYNTH_PROMPT = """You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "{language}"

## Robot API (the only functions you may call)
{api}
## Examples
For each scene below (as the program sees it), a supervisor demonstrated the correct actions.
Your program must reproduce the supervisor's choices on every example and generalize to new scenes.
{examples}{failures}
## Current program (it disagrees with the supervisor on some examples)
```python
{code}
```

## Output
Write a function `def program(robot):` that agrees with the supervisor on every example. Keep it short.
Output only the Python code in a single code block, no explanation.
"""

FAILURES_NOTE = """
## Failures
On each scene below, the program's actions failed: the environment reported that the task was not
completed. The correct actions are not known. Your program must not repeat these actions there.
{failed}"""

REPAIR_PROMPT = """You are fixing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "{language}"

## Robot API (the only functions you may call)
{api}
## Current program
```python
{code}
```

## What happened
The program was run on a new scene. {outcome} The environment's success check reports that the
task was NOT completed.

The scene, as the program saw it:
objects:
{objects}
fixtures: {fixtures}
gripper at {gripper}

## Output
Write a corrected `def program(robot):` that completes the task on this kind of scene and still
works on the scenes where the current program already worked. Keep it short.
Output only the Python code in a single code block, no explanation.
"""


def outcome_text(scene, trace, status, err):
    """What the robot did, as the environment's failure report tells the LLM."""
    names = {o["id"]: o for o in scene["objects"] + scene.get("fixtures", [])}

    def d(i):
        o = names.get(i, {})
        return f"the {o.get('description', i)} at {tuple(o.get('pos', ()))}"

    acts = [f"{'grasped' if a == 'grasp' else 'placed it on'} {d(i)}" for a, i in trace]
    done = ("It " + ", then ".join(acts) + "." if acts else "It did not grasp anything.")
    if status != "completed":
        done += f" It stopped with an error: {err}"
    else:
        done += " It finished without an error."
    return done


def describe_correct(scene):
    seen = {o["id"]: o for o in scene["objects"] + scene.get("fixtures", [])}
    regions = {r["name"]: r for r in scene.get("regions", [])}
    parts = []
    for act, x in scene["correct"]:
        if act == "grasp":
            o = seen.get(x, {"description": x, "pos": [0, 0]})
            parts.append(f"pick up the {o['description']} at ({o['pos'][0]:.3f}, {o['pos'][1]:.3f})")
        elif act == "place_on":
            o = seen.get(x, {"description": x, "pos": [0, 0]})
            parts.append(f"put it on the {o['description']} at ({o['pos'][0]:.3f}, {o['pos'][1]:.3f})")
        else:
            c = regions[x]["center"]
            parts.append(f"put it down on the table at ({c[0]:.3f}, {c[1]:.3f})")
    return "; then ".join(parts)


def synthesize(T, labeled, code, model, path, max_examples=8, failed=()):
    """LLM writes a program consistent with the labeled scenes (DAgger aggregation step).
    failed: (scene id, trace, status, err) of executions the environment reported as failures."""
    def objects_of(scene):
        return "\n".join(f"    {o.description:22s} category={o.category:12s} pos={o.pos} size={o.size}"
                         for o in replay.ReplayRobot(scene).objects())
    exs = []
    for i, s in enumerate(labeled[-max_examples:], 1):
        sc = T.scenes[s]
        exs.append(f"### Example {i}\n  objects:\n{objects_of(sc)}\n"
                   f"  correct actions: {describe_correct(sc)}\n")
    fails = []
    for i, (s, tr, st, err) in enumerate(failed[-max_examples:], 1):
        sc = T.scenes[s]
        fails.append(f"### Failure {i}\n  objects:\n{objects_of(sc)}\n"
                     f"  what the program did: {outcome_text(sc, tr, st, err)}\n")
    first = labeled[0] if labeled else failed[0][0]
    prompt = SYNTH_PROMPT.format(language=T.scenes[first]["instruction"], api=API_DOC,
                                 examples="\n".join(exs) if exs else "(none yet)\n",
                                 failures=FAILURES_NOTE.format(failed="\n".join(fails)) if fails else "",
                                 code=code.strip())
    new = extract_code(llm(prompt, model))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(new)
    return new


# ------------------------------------------------------------------ ensemble methods

def run_ensemble_method(T, order, synth_model=None, outdir=None, tag="", fail_feedback=False, start=None,
                         upfront_calls=0):
    """EnsembleDAgger loop (Algorithm 1) with an oracle expert.
    fail_feedback: after the environment reports a failure, the executed plan becomes a negative
    record: members that would execute it lose agreement, and synthesis is told what failed.
    start: begin from this program alone instead of the whole pool (ask_first); upfront_calls:
    expert calls made before deployment."""
    stream, held = stream_ids(T, order)
    labels, learner, fails, calls, synth = {}, start or T.P, 0, upfront_calls, 0
    neg = {}                                  # scene -> outcome key the environment reported as failed
    paths, local = [start] if start else list(T.paths), {}   # this stream's own pool (synthesized programs stay local)
    code_of = {p: open(os.path.join(T.exp, p)).read() for p in T.paths}

    def o(p, s):
        return local[(p, s)] if (p, s) in local else T.o(p, s)

    def miss_of(p, labels):
        return (sum(o(p, x)[0] != lab for x, lab in labels.items())
                + sum(o(p, x)[0] == bad for x, bad in neg.items()))

    def members_of(labels):
        if not labels and not neg:
            return list(paths)
        miss = {p: miss_of(p, labels) for p in paths}
        n = len(labels) + len(neg)
        top = max(n - m for m in miss.values())
        return [p for p in paths if (n - miss[p]) >= top - 0.1 * n]

    def learner_l(labels, members, current):
        def score(p):
            return -miss_of(p, labels)
        best = max(score(p) for p in members)
        return current if current in members and score(current) == best else \
            max(members, key=lambda p: (score(p), p == T.P))

    def aggregate():
        """DAgger aggregation: if no program agrees with every label (and avoids every reported
        failure), ask the LLM for one that does."""
        nonlocal synth, members, learner
        if not synth_model or not miss_of(learner, labels):
            return
        synth += 1
        path = os.path.join(outdir, "synth", f"{tag}_t{T.task}_o{order}_{synth:03d}.py")
        try:
            new = synthesize(T, list(labels), code_of[learner], synth_model, path, failed=failed)
            fn = replay.load_program(path)
            name = os.path.relpath(path, T.exp)
            for x, xs in T.scenes.items():
                local[(name, x)] = run(fn, xs)
            paths.append(name)
            code_of[name] = new
            members = members_of(labels)
            learner = learner_l(labels, members, learner)
        except Exception:  # noqa: BLE001  (bad program: keep the old pool)
            pass

    def report_failure(s, key, tr, st, err):
        """Environment failure feedback: the executed plan is a negative record for this scene."""
        nonlocal members, learner
        neg[s] = key
        failed.append((s, tr, st, err))
        members = members_of(labels)
        learner = learner_l(labels, members, learner)
        aggregate()

    failed = []
    for s in stream:
        sc = T.scenes[s]
        members = members_of(labels)
        learner = learner if learner in members else learner_l(labels, members, learner)
        plans = {o(p, s)[0] for p in members}
        if len(plans) > 1:                         # members disagree: query the expert, who acts correctly
            calls += 1
            labels[s] = truth_key(sc)
            members = members_of(labels)
            learner = learner_l(labels, members, learner)
            aggregate()
            continue
        key, ok, _, st, err, tr = o(learner, s)
        fails += not ok
        if fail_feedback and not ok:
            report_failure(s, key, tr, st, err)
    he = held_err(T, lambda x: o(learner, x)[1], held)
    return {"failures": fails, "expert_calls": calls, "llm_program_calls": synth,
            "held_error": he, "n_stream": len(stream), "final": learner}


def clarified_program(T):
    """ask_first: before deployment the user is shown the LLM's readings of the instruction (one per
    interpretation program) and picks the one they mean (one expert call). The simulated user picks
    the reading whose program is correct on the most test scenes, i.e. closest to their intent."""
    interp = [p for p in T.paths if p in T.interp]
    if not interp:
        return T.P
    return max(interp, key=lambda p: (sum(T.o(p, s)[1] for s in T.test), -interp.index(p)))


# ------------------------------------------------------------------ naive DAgger

def run_naive(T, order, model, outdir):
    """fail-then-repair with real LLM repairs."""
    stream, held = stream_ids(T, order)
    code = open(os.path.join(T.exp, T.P)).read()
    fn = T.fn[T.P]

    def val_acc(f):
        return float(np.mean([run(f, T.scenes[s])[1] for s in T.val]))

    cur_val = val_acc(fn)
    fails = calls = accepted = 0
    for s in stream:
        sc = T.scenes[s]
        key, ok, raw, st, err, tr = run(fn, sc)
        if ok:
            continue
        fails += 1
        r = replay.ReplayRobot(sc)
        objs = "\n".join(f"  {o.description:24s} category={o.category:13s} pos={o.pos} size={o.size}"
                         for o in r.objects())
        fix = ", ".join(o.category for o in r.fixtures())
        prompt = REPAIR_PROMPT.format(language=sc["instruction"], api=API_DOC, code=code.strip(),
                                      outcome=outcome_text(sc, tr, st, err), objects=objs,
                                      fixtures=fix, gripper=r.gripper_pos())
        new = extract_code(llm(prompt, model))
        calls += 1
        path = os.path.join(outdir, "repairs", f"t{T.task}_none_o{order}_{calls:03d}.py")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w").write(new)
        try:
            nf = replay.load_program(path)
            nv = val_acc(nf)
        except Exception:  # noqa: BLE001
            continue
        if nv >= cur_val:
            code, fn, cur_val, accepted = new, nf, nv, accepted + 1
    he = held_err(T, lambda x: run(fn, T.scenes[x])[1], held)
    return {"failures": fails, "expert_calls": 0, "llm_program_calls": calls,
            "held_error": he, "n_stream": len(stream), "accepted": accepted}


# ------------------------------------------------------------------ main

POOL = {"naive": "no_interp", "ensemble": "no_interp", "ens_interp": "all", "ask_first": "all"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp", required=True, help="directory with scenes.jsonl and programs/manifest.jsonl")
    ap.add_argument("--methods", default="naive,ensemble,ens_interp,ask_first")
    ap.add_argument("--orders", default="0,1,2")
    ap.add_argument("--model", default="gpt-6.2-sol", help="model for repairs and synthesis")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--out", required=True)
    ap.add_argument("--no-synth", action="store_true",
                    help="ensemble methods only select from the pool (no LLM calls; naive is skipped)")
    ap.add_argument("--resume", action="store_true", help="skip (method, task, order) rows already in results.jsonl")
    ap.add_argument("--fail-feedback", action="store_true",
                    help="ensemble methods also learn from failures the environment reports (as naive does)")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    scenes = [json.loads(l) for l in open(os.path.join(a.exp, "scenes.jsonl"))]
    manifest = [json.loads(l) for l in open(os.path.join(a.exp, "programs", "manifest.jsonl"))]
    tasks = sorted({s["task"] for s in scenes})
    methods = [m for m in a.methods.split(",") if not (m == "naive" and a.no_synth)]
    T_all = {(t, pool): Task(a.exp, t, scenes, manifest, pool)
             for t in tasks for pool in {POOL[m] for m in methods}}
    jobs = [(m, t, int(o)) for m in methods for t in tasks for o in a.orders.split(",")]
    res_path = os.path.join(a.out, "results.jsonl")
    if a.resume and os.path.exists(res_path):
        done = {(r["method"], r["task"], r["order"]) for r in map(json.loads, open(res_path))}
        jobs = [j for j in jobs if j not in done]
        print(f"resume: {len(done)} done, {len(jobs)} to run", flush=True)

    def do(job):
        m, t, o = job
        T = T_all[(t, POOL[m])]
        t0 = time.time()
        if m == "naive":
            r = run_naive(T, o, a.model, a.out)
        else:
            start = clarified_program(T) if m == "ask_first" else None
            r = run_ensemble_method(T, o, synth_model=None if a.no_synth else a.model, outdir=a.out, tag=m,
                                     fail_feedback=a.fail_feedback, start=start,
                                     upfront_calls=int(m == "ask_first"))
        r.update(exp=os.path.basename(a.exp.rstrip("/")), method=m, task=t, order=o, synth=not a.no_synth,
                 fail_feedback=a.fail_feedback, model=a.model, seconds=round(time.time() - t0, 1))
        with _lock:
            with open(res_path, "a") as f:
                f.write(json.dumps(r) + "\n")
        print(json.dumps({k: r.get(k) for k in ("method", "task", "order", "failures", "expert_calls",
                                                  "llm_program_calls", "held_error")}), flush=True)
        return r

    with ThreadPoolExecutor(a.workers) as ex:
        list(ex.map(do, jobs))
    print("done")


if __name__ == "__main__":
    main()
