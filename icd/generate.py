"""Ask an LLM (via the codex CLI) to write program(robot) for a task.

Example:
  python generate.py --suite libero_goal --task 8 \
      --language "put the black bowl on the plate" --out runs/demo/codex_bowl.py
"""
import argparse
import json
import os
import re
import subprocess
import tempfile
import time

import numpy as np

from api import API_DOC, RobotAPI

PROMPT = """You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "{language}"

## Robot API (the only functions you may call)
{api}
## Example scene (one of the scenes you are validated on)
objects:
{objects}
fixtures: {fixtures}
gripper at {gripper}

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.
"""


def describe_scene(suite, task_id, init_idx=0):
    import sim                          # LIBERO is needed only here, to read a live scene
    from primitives import Robot
    env, task, inits = sim.make_env(suite, task_id)
    env.reset()
    env.set_init_state(inits[init_idx])
    for _ in range(10):
        env.step(np.zeros(7))
    api = RobotAPI(Robot(env), seed=init_idx)
    objs = "\n".join(f"  {o.description:24s} category={o.category:13s} pos={o.pos} size={o.size}"
                     for o in api.objects())
    fix = ", ".join(o.category for o in api.fixtures())
    grip = api.gripper_pos()
    env.close()
    return task, objs, fix, grip


def record_claude_usage(path, model, response, returncode):
    usage = response.get("usage")
    token_fields = ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")
    tokens = {key: usage[key] for key in token_fields if key in usage} if isinstance(usage, dict) else None
    record = {"time": time.time(), "model": model, "returncode": returncode,
              "subtype": response.get("subtype"), "usage": tokens}
    with open(path, "a", encoding="utf-8") as log:
        log.write(json.dumps(record) + "\n")


def call_llm(prompt, model=None, timeout=300, images=None):
    """Run `codex exec` read-only and return the last message. ``images``: files to attach.
    Models named claude-* run through Claude Code (`claude -p`, all tools disabled) instead."""
    if model and model.startswith("claude"):
        assert not images, "images are only supported through codex"
        usage_log = os.environ.get("CLAUDE_USAGE_LOG")
        output_format = "json" if usage_log else "text"
        with tempfile.TemporaryDirectory() as d:
            try:
                r = subprocess.run(["claude", "-p", "--model", model, "--output-format", output_format,
                                    "--tools", "", "--no-session-persistence"], input=prompt, cwd=d,
                                   capture_output=True, text=True, timeout=timeout, check=not usage_log)
            except subprocess.TimeoutExpired:
                if usage_log:
                    record_claude_usage(usage_log, model, {"subtype": "timeout"}, None)
                raise
        if not usage_log:
            return r.stdout
        try:
            response = json.loads(r.stdout)
        except json.JSONDecodeError:
            response = {}
        record_claude_usage(usage_log, model, response, r.returncode)
        r.check_returncode()
        result = response.get("result")
        if response.get("is_error") or not isinstance(result, str):
            raise RuntimeError(f"Claude did not return a successful result ({response.get('subtype', 'unknown')})")
        return result
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, "out.md")
        cmd = ["codex", "exec", "--sandbox", "read-only", "--skip-git-repo-check", "--ephemeral"]
        for im in images or []:
            cmd += ["-i", os.path.abspath(im)]
        cmd += ["-o", out]
        if model:
            cmd += ["-m", model]
        cmd.append(prompt)
        subprocess.run(cmd, cwd=d, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                       stderr=subprocess.DEVNULL, timeout=timeout, check=True)
        return open(out).read()


def extract_code(text):
    m = re.search(r"```(?:python)?\n(.*?)```", text, re.S)
    return (m.group(1) if m else text).strip() + "\n"


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--suite", default="libero_goal")
    p.add_argument("--task", type=int, default=8)
    p.add_argument("--language", default=None)
    p.add_argument("--model", default=None)
    p.add_argument("--out", required=True)
    a = p.parse_args()
    task, objs, fix, grip = describe_scene(a.suite, a.task)
    prompt = PROMPT.format(language=a.language or task.language, api=API_DOC,
                           objects=objs, fixtures=fix, gripper=grip)
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    open(a.out.replace(".py", "_prompt.md"), "w").write(prompt)
    code = extract_code(call_llm(prompt, a.model))
    open(a.out, "w").write(code)
    print(code)
