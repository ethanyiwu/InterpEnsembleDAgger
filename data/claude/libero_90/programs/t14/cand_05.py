def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    plate = next(o for o in objs if o.category == "plate")

    cx = sum(b.pos[0] for b in bowls) / len(bowls)
    cy = sum(b.pos[1] for b in bowls) / len(bowls)
    target = min(bowls, key=lambda b: (b.pos[0] - cx) ** 2 + (b.pos[1] - cy) ** 2)

    for attempt in range(3):
        try:
            robot.grasp(target)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
