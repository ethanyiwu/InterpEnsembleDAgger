def program(robot):
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description)
    blocks = [o for o in objs if o.category == "block" and "green" in o.description]
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                break
            except PrimitiveError:
                continue
        else:
            continue
        robot.place_on(bowl)
