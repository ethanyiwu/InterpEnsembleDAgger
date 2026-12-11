def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]
    if not blocks:
        return

    x, y, _ = bowl.pos
    dx = max(o.size[0] for o in blocks) / 2 + 0.001
    dy = max(o.size[1] for o in blocks) / 2 + 0.001
    offsets = {
        1: [(0, 0)],
        2: [(-dx, 0), (dx, 0)],
        3: [(-dx, -dy), (-dx, dy), (dx, 0)],
    }.get(len(blocks), [(-dx, -dy), (-dx, dy), (dx, -dy), (dx, dy)])

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if i < len(offsets):
            ox, oy = offsets[i]
            robot.place_at(x + ox, y + oy)
        else:
            robot.place_on(bowl)
