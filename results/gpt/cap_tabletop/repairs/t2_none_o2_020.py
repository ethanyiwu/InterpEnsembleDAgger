def program(robot):
    objects = robot.objects()
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]
    if not blocks:
        return

    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    x, y, _ = bowl.pos
    dx = min(max(o.size[0] for o in blocks) / 2 + 0.002, bowl.size[0] / 5)
    dy = min(max(o.size[1] for o in blocks) / 2 + 0.002, bowl.size[1] / 5)
    if len(blocks) == 1:
        spots = [(0, 0)]
    elif len(blocks) == 2:
        spots = [(-dx, 0), (dx, 0)]
    else:
        spots = [(-dx, -dy), (dx, dy), (-dx, dy), (dx, -dy)]

    for i, block in enumerate(blocks):
        ox, oy = spots[i % len(spots)]
        robot.grasp(block)
        robot.place_at(x + ox, y + oy)
