def program(robot):
    objs = robot.objects()
    bowls = sorted([o for o in objs if o.category == "bowl" and "black" in o.description.lower()],
                   key=lambda o: o.pos[0])
    plate = next(o for o in objs if o.category == "plate")
    target = bowls[len(bowls) // 2]
    robot.grasp(target)
    robot.place_on(plate)
