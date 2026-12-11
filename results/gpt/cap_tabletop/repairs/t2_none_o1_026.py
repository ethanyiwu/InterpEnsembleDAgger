def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    x, y, _ = bowl.pos
    width = max((o.size[0] for o in blocks), default=0)
    offset = width / 2 + 0.003
    side_by_side = len(blocks) == 2 and 2 * offset + width <= 0.8 * bowl.size[0]

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if side_by_side:
            robot.place_at(x + (2 * i - 1) * offset, y)
        else:
            robot.place_on(bowl)
