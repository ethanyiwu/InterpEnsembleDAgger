def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]
    if not blocks:
        return

    x, y, _ = bowl.pos
    width, depth, _ = bowl.size
    step = max(o.size[0] for o in blocks) + 0.004
    spread = (len(blocks) - 1) * step / 2
    row_width = 2 * spread + step
    row_depth = max(o.size[1] for o in blocks)
    fits = (row_width / width) ** 2 + (row_depth / depth) ** 2 < 1

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if spread and fits:
            robot.place_at(x + i * step - spread, y)
        else:
            robot.place_on(bowl)
