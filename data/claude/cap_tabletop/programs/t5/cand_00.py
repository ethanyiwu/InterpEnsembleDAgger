def program(robot):
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "blue" in o.description)
    sun_colors = ("yellow", "gold", "orange")
    blocks = [o for o in objs if o.category == "block"
              and any(c in o.description for c in sun_colors)]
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
