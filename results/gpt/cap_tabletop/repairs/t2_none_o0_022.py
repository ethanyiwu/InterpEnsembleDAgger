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
    dx = max(o.size[0] for o in blocks)
    dy = max(o.size[1] for o in blocks)
    sx = 0.55 * dx if len(blocks) > 2 else 0
    sy = 0.55 * dy
    fits = ((2 * sx + dx) / bowl.size[0]) ** 2 + ((2 * sy + dy) / bowl.size[1]) ** 2 < 1

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if 2 <= len(blocks) <= 4 and fits:
            robot.place_at(x + (-sx if i < 2 else sx),
                           y + (-sy if i % 2 == 0 else sy))
        else:
            robot.place_on(bowl)
