def program(robot):
    objs = robot.objects()
    plate = min((o for o in objs if "plate" in o.description.lower()), key=lambda o: o.size[2])
    bowls = sorted(
        (o for o in objs if "bowl" in o.description.lower() and o is not plate),
        key=lambda o: (("black" not in o.description.lower()), -o.pos[0]),
    )
    robot.grasp(bowls[0])
    robot.place_on(plate)
