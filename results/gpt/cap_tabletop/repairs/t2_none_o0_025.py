def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and "brown" in o.description.lower().split())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    offsets = [(0, 0)]
    if len(blocks) > 1:
        dx = 0.525 * max(o.size[0] for o in blocks)
        offsets = [(-dx, 0), (dx, 0)]
        if len(blocks) > 2:
            dy = 0.525 * max(o.size[1] for o in blocks)
            offsets = [(-dx, -dy), (dx, -dy), (-dx, dy), (dx, dy)]

    x, y, _ = bowl.pos
    for i, block in enumerate(blocks):
        ox, oy = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + ox, y + oy)
