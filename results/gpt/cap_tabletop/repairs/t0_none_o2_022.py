def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]
    if not blocks:
        return

    x, y, _ = bowl.pos
    dx = max(o.size[0] for o in blocks) / 2 + 0.002
    dy = max(o.size[1] for o in blocks) / 2 + 0.002
    if len(blocks) == 1:
        slots = [(0, 0)]
    elif len(blocks) == 2:
        slots = [(-dx, 0), (dx, 0)]
    else:
        slots = [(-dx, -dy), (dx, dy), (-dx, dy), (dx, -dy)]

    for i, block in enumerate(blocks):
        ox, oy = slots[i % len(slots)]
        robot.grasp(block)
        robot.place_at(x + ox, y + oy)
