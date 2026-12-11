def program(robot):
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    greens = ("green", "forest", "emerald", "olive", "lime")
    blocks = [o for o in objs if o.category == "block"
              and any(g in o.description.lower() for g in greens)]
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
