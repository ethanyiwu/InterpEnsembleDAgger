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
    dx = min(bowl.size[0] / 6, max(o.size[0] for o in blocks) / 2 + 0.001)
    dy = min(bowl.size[1] / 6, max(o.size[1] for o in blocks) / 2 + 0.001)
    if len(blocks) == 1:
        offsets = [(0, 0)]
    elif len(blocks) == 2:
        offsets = [(-dx, 0), (dx, 0)]
    else:
        offsets = [(-dx, -dy), (dx, -dy), (-dx, dy), (dx, dy)]

    for i, block in enumerate(blocks):
        ox, oy = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + ox, y + oy)
