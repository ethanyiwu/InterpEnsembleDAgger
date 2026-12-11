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

    x, y, _ = bowl.pos
    dx = min(0.55 * max(o.size[0] for o in blocks), 0.18 * bowl.size[0])
    dy = min(0.55 * max(o.size[1] for o in blocks), 0.18 * bowl.size[1])
    slots = [(0, 0)]
    if len(blocks) == 2:
        slots = [(-dx, 0), (dx, 0)]
    elif len(blocks) > 2:
        slots = [(-dx, -dy), (dx, dy), (-dx, dy), (dx, -dy)]

    for i, block in enumerate(blocks):
        ox, oy = slots[i % len(slots)]
        robot.grasp(block)
        robot.place_at(x + ox, y + oy)
