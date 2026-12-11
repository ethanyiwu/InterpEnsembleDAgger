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
    dx = (max(o.size[0] for o in blocks) + 0.002) / 2
    dy = (max(o.size[1] for o in blocks) + 0.002) / 2
    for i, block in enumerate(blocks):
        offset_x = (2 * (i % 2) - 1) * dx if len(blocks) > 1 else 0
        offset_y = (2 * ((i // 2) % 2) - 1) * dy if len(blocks) > 2 else 0
        robot.grasp(block)
        robot.place_at(x + offset_x, y + offset_y)
