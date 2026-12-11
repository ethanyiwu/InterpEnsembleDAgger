def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]
    x, y, _ = bowl.pos
    count = len(blocks)
    dx = max((o.size[0] for o in blocks), default=0)
    dy = max((o.size[1] for o in blocks), default=0)
    fits = (2 <= count <= 4 and 2.1 * dx <= bowl.size[0]
            and (dy if count == 2 else 2.1 * dy) <= bowl.size[1])

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            ox = (0.55 if i % 2 else -0.55) * dx
            oy = 0 if count == 2 else (0.55 if i >= 2 else -0.55) * dy
            robot.place_at(x + ox, y + oy)
        else:
            robot.place_on(bowl)
