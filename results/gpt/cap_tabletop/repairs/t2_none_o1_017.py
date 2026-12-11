def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    x, y, _ = bowl.pos
    dx, dy, _ = bowl.size
    count = len(blocks)
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if count > 4:
            robot.place_on(bowl)
        else:
            offset_x = (2 * (i % 2) - 1) * 0.18 * dx if count > 1 else 0
            offset_y = (2 * (i // 2) - 1) * 0.18 * dy if count > 2 else 0
            robot.place_at(x + offset_x, y + offset_y)
