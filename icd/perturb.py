"""Build perturbed LIBERO scenes by editing BDDL files."""
import os
import re

from sim import get_libero_path

RUNS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "runs")


def original_bddl(task):
    return os.path.join(get_libero_path("bddl_files"), task.problem_folder, task.bddl_file)


def add_object(bddl_text, obj_type, region_name, ranges, inst_name=None):
    """Add one object of obj_type placed on the main table inside ranges=(x0,y0,x1,y1)."""
    n = 1
    while f"{obj_type}_{n} " in bddl_text or f"{obj_type}_{n}\n" in bddl_text:
        n += 1
    inst = inst_name or f"{obj_type}_{n}"
    region = (f"      ({region_name}\n          (:target main_table)\n          (:ranges (\n"
              f"              ({ranges[0]} {ranges[1]} {ranges[2]} {ranges[3]})\n            )\n          )\n      )\n")
    bddl_text = bddl_text.replace("    (:regions\n", "    (:regions\n" + region, 1)
    # LIBERO keeps only one declaration line per type, so join an existing line if there is one
    line = re.search(rf"^(\s+)(\S[^\n]*?) - {re.escape(obj_type)}$", bddl_text, re.M)
    if line:
        bddl_text = bddl_text.replace(line.group(0), f"{line.group(1)}{line.group(2)} {inst} - {obj_type}", 1)
    else:
        bddl_text = bddl_text.replace("  (:objects\n", f"  (:objects\n    {inst} - {obj_type}\n", 1)
    bddl_text = bddl_text.replace("  (:init\n", f"  (:init\n    (On {inst} main_table_{region_name})\n", 1)
    return bddl_text, inst


def set_language(bddl_text, language):
    return re.sub(r"\(:language [^)]*\)", f"(:language {language})", bddl_text, count=1)


def set_goal(bddl_text, actions):
    """Make the success check match ``actions`` = [["grasp", X], ["place_on", Y]]:
    goal (On X Y) and obj_of_interest X, Y. Needed when a re-sampled layout makes a
    different bowl the right one (LIBERO's own goal always names akita_black_bowl_1)."""
    (_, x), (_, y) = actions
    bddl_text = re.sub(r"\(:goal.*\)\s*\)\s*$", f"(:goal\n    (And (On {x} {y}))\n  )\n\n)\n",
                       bddl_text, count=1, flags=re.S)
    return re.sub(r"\(:obj_of_interest[^)]*\)", f"(:obj_of_interest\n    {x}\n    {y}\n  )",
                  bddl_text, count=1)


def write(bddl_text, name):
    d = os.path.join(RUNS, "bddl")
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, name + ".bddl")
    open(path, "w").write(bddl_text)
    return path
