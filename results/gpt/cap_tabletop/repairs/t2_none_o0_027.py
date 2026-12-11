def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    x, y, _ = bowl.pos
    dx, dy = 0.18 * bowl.size[0], 0.18 * bowl.size[1]
    spots = [(0, 0)] if len(blocks) == 1 else [(-dx, 0), (dx, 0)]
    if len(blocks) > 2:
        spots = [(-dx, -dy), (dx, -dy), (-dx, dy), (dx, dy)]

    for i, block in enumerate(blocks):
        offset_x, offset_y = spots[i % len(spots)]
        robot.grasp(block)
        robot.place_at(x + offset_x, y + offset_y)
