def program(robot):
    ocean = ("blue", "cyan", "teal", "turquoise", "aqua", "navy", "azure", "cerulean", "sea")
    objs = robot.objects()
    bowl = next((o for o in objs if o.category == "bowl" and "yellow" in o.description.lower()), None)
    if bowl is None:
        return
    blocks = [o for o in objs if o.category == "block"
              and any(c in o.description.lower() for c in ocean)]
    bx, by = bowl.pos[0], bowl.pos[1]
    r = max(0.0, min(bowl.size[0], bowl.size[1]) / 2 - 0.035)
    n = max(1, len(blocks))
    spots = [(bx, by)] if len(blocks) == 1 else \
            [(bx + r * math.cos(2 * math.pi * i / n), by + r * math.sin(2 * math.pi * i / n)) for i in range(n)]

    def inside(o):
        return (abs(o.pos[0] - bx) < bowl.size[0] / 2 and abs(o.pos[1] - by) < bowl.size[1] / 2
                and o.pos[2] < bowl.pos[2] + bowl.size[2])

    for b, (x, y) in zip(blocks, spots):
        for _ in range(3):
            cur = next((o for o in robot.objects() if o.description == b.description), b)
            if inside(cur):
                break
            try:
                robot.grasp(cur)
            except PrimitiveError:
                continue
            robot.place_at(x, y)
