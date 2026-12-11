You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "put the white mug on the plate and put the chocolate pudding to the right of the plate"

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
  plate                    category=plate         pos=(0.149, 0.007, 0.446) size=(0.137, 0.138, 0.019)
  white mug                category=mug           pos=(-0.095, -0.134, 0.49) size=(0.096, 0.125, 0.106)
  red mug                  category=mug           pos=(-0.221, 0.02, 0.503) size=(0.093, 0.123, 0.133)
  chocolate pudding box    category=box           pos=(-0.039, 0.117, 0.45) size=(0.08, 0.046, 0.027)
fixtures: 
gripper at (-0.054, -0.008, 0.696)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Interpretation to implement
Implement exactly this reading of the instruction, even if you would have chosen another one:
Functional object matching: Select a white handled drinking cup even if categorized as a cup rather than a mug and a chocolate-pudding container even if categorized as food rather than a box, then center the cup on the plate and place the pudding container entirely beyond the plate’s negative-y edge.
