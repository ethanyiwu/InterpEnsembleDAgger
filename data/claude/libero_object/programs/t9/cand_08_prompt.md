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
  chocolate pudding box    category=box           pos=(-0.2, -0.08, 0.014) size=(0.08, 0.046, 0.027)
  basket                   category=basket        pos=(0.011, 0.27, 0.071) size=(0.157, 0.17, 0.141)
  cream cheese box         category=cream_cheese  pos=(0.047, -0.104, 0.009) size=(0.081, 0.043, 0.018)
  butter box               category=box           pos=(0.096, -0.196, 0.009) size=(0.076, 0.04, 0.017)
  orange juice carton      category=carton        pos=(0.15, 0.03, 0.066) size=(0.053, 0.053, 0.131)
  tomato sauce can         category=can           pos=(-0.15, 0.057, 0.038) size=(0.063, 0.062, 0.076)
  milk carton              category=carton        pos=(-0.117, -0.244, 0.066) size=(0.053, 0.053, 0.131)
fixtures: 
gripper at (-0.153, -0.009, 0.257)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Existing program
Here is a program that already solves this task on the example scene:
```python
def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in ("tomato", "ketchup"))]
    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
```
Write a *different* program for the same task. It must still complete the task correctly, but
identify the objects in a different way where that is reasonable.
