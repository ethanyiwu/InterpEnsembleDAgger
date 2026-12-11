You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "pick up the black bowl between the plate and the ramekin and place it on the plate"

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
  cookie box               category=cookie_box    pos=(0.068, 0.038, 0.909) size=(0.083, 0.062, 0.019)
  plate                    category=plate         pos=(0.069, 0.209, 0.909) size=(0.139, 0.139, 0.019)
  ramekin                  category=ramekin       pos=(-0.192, 0.197, 0.921) size=(0.089, 0.089, 0.042)
  black bowl               category=bowl          pos=(-0.097, 0.197, 0.926) size=(0.107, 0.107, 0.053)
  black bowl               category=bowl          pos=(-0.184, 0.326, 0.925) size=(0.107, 0.107, 0.051)
fixtures: cabinet, stove
gripper at (-0.2, -0.003, 1.187)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.
