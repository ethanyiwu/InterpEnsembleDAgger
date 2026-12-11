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
    dx = 0.55 * max(o.size[0] for o in blocks)
    dy = 0.55 * max(o.size[1] for o in blocks)
    slots = [(0, 0)]
    if len(blocks) == 2:
        slots = [(0, -dy), (0, dy)]
    elif len(blocks) >= 3:
        slots = [(-dx, -dy), (dx, dy), (-dx, dy), (dx, -dy)]

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if i < len(slots):
            ox, oy = slots[i]
            robot.place_at(x + ox, y + oy)
        else:
            robot.place_on(bowl)
