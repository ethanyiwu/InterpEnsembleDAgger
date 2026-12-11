def program(robot):
    ocean = ("blue", "cyan", "teal", "turquoise", "aqua", "navy", "azure", "cerulean", "sea")
    objs = robot.objects()
    bowl = next((o for o in objs if o.category == "bowl" and "yellow" in o.description.lower()), None)
    if bowl is None:
        return
    blocks = [o for o in objs if o.category == "block"
              and any(c in o.description.lower() for c in ocean)]
    n = len(blocks)
    bx, by, _ = bowl.pos
    r = max(0.0, min(bowl.size[0], bowl.size[1]) / 2 - 0.035)
    for i, b in enumerate(blocks):
        for _ in range(3):
            try:
                robot.grasp(b)
            except PrimitiveError:
                continue
            if n == 1:
                robot.place_on(bowl)
            else:
                a = 2 * math.pi * i / n
                robot.place_at(bx + r * math.cos(a), by + r * math.sin(a))
            break
