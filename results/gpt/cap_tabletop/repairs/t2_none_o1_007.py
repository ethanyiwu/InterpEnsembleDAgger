def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    x, y, _ = bowl.pos
    dx, dy = (0.175 * size for size in bowl.size[:2])
    offsets = [(-dx, -dy), (dx, -dy), (-dx, dy), (dx, dy)]
    if len(blocks) == 1:
        offsets = [(0, 0)]
    elif len(blocks) == 2:
        offsets = [(-dx, 0), (dx, 0)]

    for i, block in enumerate(blocks):
        ox, oy = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + ox, y + oy)
