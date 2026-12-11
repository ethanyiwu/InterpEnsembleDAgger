def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]
    if not blocks:
        return

    half = max(max(o.size[:2]) for o in blocks) / 2
    d = half * 1.05
    offsets = {
        1: [(0, 0)],
        2: [(-d, 0), (d, 0)],
        3: [(-d, -2*d/3), (d, -2*d/3), (0, 4*d/3)],
        4: [(-d, -d), (d, -d), (-d, d), (d, d)],
    }.get(len(blocks), [])
    x, y, _ = bowl.pos
    rx, ry = bowl.size[0] / 2, bowl.size[1] / 2
    fits = offsets and all(((abs(dx) + half) / rx)**2
                           + ((abs(dy) + half) / ry)**2 <= 1
                           for dx, dy in offsets)
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            dx, dy = offsets[i]
            robot.place_at(x + dx, y + dy)
        else:
            robot.place_on(bowl)
