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
    dx = min(bowl.size[0] / 5, 0.55 * max(o.size[0] for o in blocks))
    dy = min(bowl.size[1] / 5, 0.55 * max(o.size[1] for o in blocks))
    for i, obj in enumerate(blocks):
        offset_x = (-dx, dx)[i % 2] if len(blocks) > 1 else 0
        offset_y = (-dy, dy)[(i // 2) % 2] if len(blocks) > 2 else 0
        robot.grasp(obj)
        robot.place_at(x + offset_x, y + offset_y)
