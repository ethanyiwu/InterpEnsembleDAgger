def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    x, y, _ = bowl.pos
    offset = sum(o.size[0] for o in blocks) / 4 + 0.002
    radius = min(bowl.size[:2]) / 2
    fits_side_by_side = len(blocks) == 2 and all(
        (offset + o.size[0] / 2)**2 + (o.size[1] / 2)**2 < radius**2
        for o in blocks
    )

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits_side_by_side:
            robot.place_at(x + (2 * i - 1) * offset, y)
        else:
            robot.place_on(bowl)
