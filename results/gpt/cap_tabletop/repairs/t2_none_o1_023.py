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
    sx = (dx + 0.002) / 2 if len(blocks) > 1 else 0
    sy = (dy + 0.002) / 2 if len(blocks) > 2 else 0
    fits = ((dx + 2 * sx) / bowl.size[0]) ** 2 + (
        (dy + 2 * sy) / bowl.size[1]) ** 2 <= 1

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits and i < 4:
            robot.place_at(x + (-sx if i % 2 == 0 else sx),
                           y + (-sy if i < 2 else sy))
        else:
            robot.place_on(bowl)
