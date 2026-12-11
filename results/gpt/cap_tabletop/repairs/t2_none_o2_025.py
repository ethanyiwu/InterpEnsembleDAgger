def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    offsets = {
        1: [(0, 0)],
        2: [(-0.18, 0), (0.18, 0)],
    }.get(len(blocks), [(-0.18, -0.17), (0.18, -0.17), (0, 0.18)])

    x, y, _ = bowl.pos
    width, depth, _ = bowl.size
    for i, block in enumerate(blocks):
        dx, dy = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + dx * width, y + dy * depth)
