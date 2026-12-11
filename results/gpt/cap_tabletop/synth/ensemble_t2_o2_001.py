def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower().split())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    x, y, _ = bowl.pos
    if len(blocks) <= 1:
        slots = [(0, 0)]
    elif len(blocks) == 2:
        slots = [(-1, 0), (1, 0)]
    else:
        slots = [(-1, -1), (1, 1), (-1, 1), (1, -1)]

    for i, block in enumerate(blocks):
        dx, dy = slots[i % len(slots)]
        robot.grasp(block)
        robot.place_at(x + 0.022 * dx, y + 0.022 * dy)
