def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower().split())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]
    if not blocks:
        return

    x, y, _ = bowl.pos
    d = max(max(o.size[:2]) for o in blocks) / 2 + 0.001
    if len(blocks) == 1:
        offsets = [(0, 0)]
    elif len(blocks) == 2:
        offsets = [(-d, 0), (d, 0)]
    else:
        offsets = [(-d, -d), (d, d), (-d, d), (d, -d)]

    for i, block in enumerate(blocks):
        dx, dy = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + dx, y + dy)
