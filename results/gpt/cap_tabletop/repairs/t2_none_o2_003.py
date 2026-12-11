def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block" and
              cool.intersection(o.description.lower().replace("-", " ").split())]

    x, y, _ = bowl.pos
    d = min(bowl.size[:2]) / 6
    offsets = {
        1: [(0, 0)],
        2: [(-d, 0), (d, 0)],
    }.get(len(blocks), [(-d, -d), (d, d), (-d, d), (d, -d)])

    for i, block in enumerate(blocks):
        dx, dy = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + dx, y + dy)
