"""LIBERO environment setup shared by all experiment scripts."""
import os
import sys


def _fix_macos_opengl_path():
    """MuJoCo 2.3.7 loads '/System/Library/OpenGL.framework/OpenGL', a legacy path that
    recent macOS only resolves for binaries built with an old SDK (e.g. conda's Python).
    Point it at the real framework path while mujoco is first imported."""
    if sys.platform != "darwin":
        return
    import ctypes
    legacy = "/System/Library/OpenGL.framework/OpenGL"
    real = "/System/Library/Frameworks/OpenGL.framework/OpenGL"
    orig = ctypes.CDLL

    def cdll(name, *args, **kwargs):
        return orig(real if name == legacy else name, *args, **kwargs)

    ctypes.CDLL = cdll
    try:
        import mujoco  # noqa: F401
    finally:
        ctypes.CDLL = orig


_fix_macos_opengl_path()

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# ICD_LIBERO=pro loads the LIBERO-PRO fork (third_party/LIBERO-PRO: extra objects and perturbed
# suites) instead of LIBERO; only the scripts that record LIBERO-PRO scenes set it.
_PRO = os.environ.get("ICD_LIBERO") == "pro"
LIBERO_DIR = os.path.join(ROOT, "third_party", "LIBERO-PRO" if _PRO else "LIBERO")
os.environ.setdefault("LIBERO_CONFIG_PATH",
                      os.path.join(ROOT, "third_party", "libero_config_pro" if _PRO else "libero_config"))
if LIBERO_DIR not in sys.path:
    sys.path.insert(0, LIBERO_DIR)


def _ensure_config():
    import yaml
    cfg_dir = os.environ["LIBERO_CONFIG_PATH"]
    cfg = os.path.join(cfg_dir, "config.yaml")
    if os.path.exists(cfg):
        return
    os.makedirs(cfg_dir, exist_ok=True)
    base = os.path.join(LIBERO_DIR, "libero", "libero")
    yaml.dump({"benchmark_root": base,
               "bddl_files": os.path.join(base, "bddl_files"),
               "init_states": os.path.join(base, "init_files"),
               "datasets": os.path.join(base, "..", "datasets"),
               "assets": os.path.join(base, "assets")}, open(cfg, "w"))


_ensure_config()

import warnings  # noqa: E402
warnings.filterwarnings("ignore")
import logging  # noqa: E402
logging.getLogger("robosuite").setLevel(logging.ERROR)

from libero.libero import benchmark, get_libero_path  # noqa: E402
from libero.libero.envs import OffScreenRenderEnv  # noqa: E402


def make_env(suite_name, task_id, render=False, bddl_file=None, size=256):
    """Create a LIBERO env. Returns (env, task, init_states)."""
    suite = benchmark.get_benchmark_dict()[suite_name]()
    task = suite.get_task(task_id)
    if bddl_file is None:
        bddl_file = os.path.join(get_libero_path("bddl_files"), task.problem_folder, task.bddl_file)
    env = OffScreenRenderEnv(bddl_file_name=bddl_file, use_camera_obs=render,
                             has_offscreen_renderer=render,
                             camera_heights=size, camera_widths=size)
    env.seed(0)
    env.reset()
    return env, task, suite.get_task_init_states(task_id)
