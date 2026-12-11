You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "put the tomato products in the basket"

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
  milk carton              category=carton        pos=(-0.121, -0.243, 0.066) size=(0.053, 0.053, 0.131)
  basket                   category=basket        pos=(0.001, 0.269, 0.071) size=(0.157, 0.17, 0.141)
  chocolate pudding box    category=box           pos=(-0.2, -0.08, 0.014) size=(0.08, 0.046, 0.027)
  tomato sauce can         category=can           pos=(-0.15, 0.057, 0.038) size=(0.063, 0.062, 0.076)
  cream cheese box         category=cream_cheese  pos=(0.05, -0.097, 0.009) size=(0.081, 0.043, 0.018)
  orange juice carton      category=carton        pos=(0.15, 0.03, 0.066) size=(0.053, 0.053, 0.131)
  butter box               category=box           pos=(0.098, -0.201, 0.009) size=(0.076, 0.04, 0.017)
fixtures: 
gripper at (-0.147, -0.004, 0.262)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.
