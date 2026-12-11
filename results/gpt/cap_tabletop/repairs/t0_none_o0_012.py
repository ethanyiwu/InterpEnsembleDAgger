def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]
    if not blocks:
        return

    dx = max(o.size[0] for o in blocks) / 2 + 0.002
    dy = max(o.size[1] for o in blocks) / 2 + 0.002
    slots = {
        1: [(0, 0)],
        2: [(-dx, 0), (dx, 0)],
        3: [(-dx, -dy), (dx, -dy), (0, dy)],
        4: [(-dx, -dy), (dx, -dy), (-dx, dy), (dx, dy)],
    }.get(len(blocks))

    x, y, _ = bowl.pos
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if slots is None:
            robot.place_on(bowl)
        else:
            ox, oy = slots[i]
            robot.place_at(x + ox, y + oy)
