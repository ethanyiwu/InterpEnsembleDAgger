def program(robot):
    objs = robot.objects()
    red = [o for o in objs if o.description.lower().split() == ["red", "block"]][0]
    bowls = [o for o in objs if "bowl" in o.description.lower()]
    rx, ry, _ = red.pos
    target = sorted(bowls, key=lambda b: (b.pos[0] - rx) ** 2 + (b.pos[1] - ry) ** 2)[0]
    for attempt in range(3):
        try:
            robot.grasp(red)
            break
        except Exception:
            if attempt == 2:
                raise
    robot.place_on(target)
