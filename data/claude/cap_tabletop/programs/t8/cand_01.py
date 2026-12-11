def program(robot):
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description)
    greens = ("green", "forest", "emerald", "olive")
    blocks = [o for o in objs if o.category == "block"
              and any(g in o.description.lower() for g in greens)]
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(bowl)
                break
            except PrimitiveError:
                continue
