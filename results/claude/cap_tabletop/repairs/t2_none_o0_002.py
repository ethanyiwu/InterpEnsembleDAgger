def program(robot):
    cool = ("blue", "green", "cyan", "purple", "violet", "teal", "turquoise", "navy", "indigo", "aqua")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "brown" in o.description)
    targets = [o for o in objs if o.category == "block" and any(c in o.description.lower() for c in cool)]
    n = len(targets)
    r = min(bowl.size[0], bowl.size[1]) / 2 - 0.035 if n > 1 else 0.0
    r = max(r, 0.0)
    for i, o in enumerate(targets):
        a = 2 * math.pi * i / max(n, 1)
        x, y = bowl.pos[0] + r * math.cos(a), bowl.pos[1] + r * math.sin(a)
        for _ in range(3):
            try:
                robot.grasp(o)
                try:
                    robot.place_at(x, y)
                except PrimitiveError:
                    robot.place_on(bowl)
                break
            except PrimitiveError:
                continue
