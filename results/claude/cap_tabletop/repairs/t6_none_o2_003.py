def program(robot):
    ocean = ("blue", "cyan", "teal", "turquoise", "aqua", "navy", "azure", "cerulean", "sea")
    objs = robot.objects()
    bowl = next((o for o in objs if o.category == "bowl" and "yellow" in o.description.lower()), None)
    if bowl is None:
        return
    blocks = [o for o in objs if o.category == "block"
              and any(c in o.description.lower() for c in ocean)]
    n = len(blocks)
    r = 0.03 if n > 1 else 0.0
    for i, b in enumerate(blocks):
        a = 2 * math.pi * i / max(n, 1)
        tx, ty = bowl.pos[0] + r * math.cos(a), bowl.pos[1] + r * math.sin(a)
        for _ in range(3):
            try:
                robot.grasp(b)
                if n > 1:
                    robot.place_at(tx, ty)
                else:
                    robot.place_on(bowl)
                break
            except PrimitiveError:
                pass
