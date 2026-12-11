import math

def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.lower() != "white mug",
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    clearance = (max(plate.size[1], mug.size[1]) + pudding.size[1]) / 2 + 0.005
    x = round(plate.pos[0] * 20) / 20
    y = math.ceil((plate.pos[1] + clearance) * 20) / 20
    robot.grasp(pudding)
    robot.place_at(x, y)
