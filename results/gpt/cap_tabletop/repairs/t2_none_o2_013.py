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
    depth = max((o.size[1] for o in blocks), default=0)
    spacing = width + 0.002
    span = (len(blocks) - 1) * spacing
    radius = min(bowl.size[:2]) / 2
    fits = ((span + width) / 2) ** 2 + (depth / 2) ** 2 < radius ** 2

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            robot.place_at(x + i * spacing - span / 2, y)
        else:
            robot.place_on(bowl)
