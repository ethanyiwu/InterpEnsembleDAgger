def program(robot):
    objects = robot.objects()
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]
    if not blocks:
        return

    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    x, y, _ = bowl.pos
    dx = (max(o.size[0] for o in blocks) + 0.002) / 2
    dy = (max(o.size[1] for o in blocks) + 0.002) / 2
    offsets = [(-dx, 0), (dx, 0)] if len(blocks) == 2 else [
        (-dx, -dy), (dx, dy), (-dx, dy), (dx, -dy)
    ]

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if 2 <= len(blocks) <= 4:
            ox, oy = offsets[i]
            robot.place_at(x + ox, y + oy)
        else:
            robot.place_on(bowl)
