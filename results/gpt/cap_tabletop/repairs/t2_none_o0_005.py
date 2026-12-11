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
    width = max(o.size[0] for o in blocks)
    depth = max(o.size[1] for o in blocks)
    spacing = width + 0.004
    span = (len(blocks) - 1) * spacing + width
    row_fits = len(blocks) > 1 and (
        (span / bowl.size[0]) ** 2 + (depth / bowl.size[1]) ** 2 < 0.85
    )

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if row_fits:
            robot.place_at(x + (i - (len(blocks) - 1) / 2) * spacing, y)
        else:
            robot.place_on(bowl)
