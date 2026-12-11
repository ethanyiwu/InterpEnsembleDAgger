def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    plate = next(o for o in objs if o.category == "plate")

    bowls.sort(key=lambda o: o.pos[0])
    target = bowls[len(bowls) // 2]

    for _ in range(3):
        try:
            robot.grasp(target)
            break
        except PrimitiveError:
            continue
    robot.place_on(plate)
