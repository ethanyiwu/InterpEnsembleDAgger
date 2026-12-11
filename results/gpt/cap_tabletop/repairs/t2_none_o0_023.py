def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    x, y, _ = bowl.pos
    dx, dy = 0.17 * bowl.size[0], 0.17 * bowl.size[1]
    if len(blocks) <= 1:
        spots = [(0, 0)]
    elif len(blocks) == 2:
        spots = [(-dx, 0), (dx, 0)]
    elif len(blocks) == 3:
        spots = [(-dx, -dy), (dx, -dy), (0, dy)]
    else:
        spots = [(-dx, -dy), (dx, dy), (dx, -dy), (-dx, dy)]

    for i, block in enumerate(blocks):
        ox, oy = spots[i % len(spots)]
        robot.grasp(block)
        robot.place_at(x + ox, y + oy)
