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
    dx = (max(o.size[0] for o in blocks) + 0.002) / 2
    dy = (max(o.size[1] for o in blocks) + 0.002) / 2
    slots = [(-dx, 0), (dx, 0)]
    if len(blocks) > 2:
        slots = [(-dx, -dy), (dx, -dy), (0, dy)] if len(blocks) == 3 else [
            (-dx, -dy), (dx, -dy), (-dx, dy), (dx, dy)
        ]

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if len(blocks) == 1:
            robot.place_on(bowl)
        else:
            ox, oy = slots[i % len(slots)]
            robot.place_at(x + ox, y + oy)
