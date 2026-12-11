def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower().split())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]
    if not blocks:
        return

    layouts = (
        ((0, 0),),
        ((-0.5, 0), (0.5, 0)),
        ((-0.5, -0.3), (0.5, -0.3), (0, 0.7)),
        ((-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)),
    )
    slots = layouts[min(len(blocks), 4) - 1]
    dx = min(bowl.size[0] / 3, max(o.size[0] for o in blocks) + 0.002)
    dy = min(bowl.size[1] / 3, max(o.size[1] for o in blocks) + 0.002)
    x, y, _ = bowl.pos
    for i, block in enumerate(blocks):
        u, v = slots[i % len(slots)]
        robot.grasp(block)
        robot.place_at(x + u * dx, y + v * dy)
