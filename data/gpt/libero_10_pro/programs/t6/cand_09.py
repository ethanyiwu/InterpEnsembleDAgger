def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if "plate" in o.description.lower())
    mug = next(o for o in objects if all(w in o.description.lower() for w in ("white", "mug")))
    pudding = next(o for o in objects if all(w in o.description.lower() for w in ("chocolate", "pudding")))

    robot.grasp(mug)
    robot.place_on(plate)
    robot.grasp(pudding)
    robot.place_at(plate.pos[0], plate.pos[1] - (plate.size[1] + pudding.size[1]) / 2 - 0.03)
