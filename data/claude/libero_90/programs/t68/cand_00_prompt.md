You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "put the yellow and white mug on the right plate"

## Robot API (the only functions you may call)
- `robot.objects()` -> list of `Obj` (in arbitrary order). Each `Obj` has:
  - `.category`: str, e.g. "bowl", "plate", "mug", "basket", "can"
  - `.description`: str, e.g. "black bowl", "white mug", "alphabet soup can"
  - `.pos`: (x, y, z) center position in meters (x forward, y left, z up)
  - `.size`: (dx, dy, dz) bounding-box size in meters
- `robot.fixtures()` -> list of `Obj` for furniture ("cabinet", "stove").
- `robot.gripper_pos()` -> (x, y, z) of the gripper.
- `robot.grasp(obj)`: pick up `obj`. Raises `PrimitiveError` if the grasp fails.
- `robot.place_on(obj)`: put the held object on top of `obj` (or into it, for a basket).
- `robot.place_at(x, y)`: put the held object down on the table at position (x, y).
The `math` module is available. Use plain Python; do not import other modules.

## Example scene (one of the scenes you are validated on)
objects:
  plate                    category=plate         pos=(0.015, 0.276, 0.446) size=(0.137, 0.138, 0.019)
  white mug                category=mug           pos=(-0.106, -0.157, 0.49) size=(0.096, 0.125, 0.106)
  red mug                  category=mug           pos=(-0.208, -0.022, 0.503) size=(0.093, 0.123, 0.133)
  yellow and white mug     category=mug           pos=(-0.071, 0.098, 0.488) size=(0.106, 0.14, 0.103)
  plate                    category=plate         pos=(-0.003, -0.293, 0.446) size=(0.137, 0.138, 0.019)
fixtures: 
gripper at (-0.066, 0.011, 0.665)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.
