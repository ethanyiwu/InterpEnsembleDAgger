import math

def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    x = round(plate.pos[0] * 20) / 20
    clearance = (plate.size[1] + pudding.size[1]) / 2 + 0.004
    y = math.ceil((plate.pos[1] + clearance) * 20) / 20

    robot.grasp(mug)
    robot.place_on(plate)
    robot.grasp(pudding)
    robot.place_at(x, y)
