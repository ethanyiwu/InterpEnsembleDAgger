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
    dx = min(0.55 * max(b.size[0] for b in blocks), bowl.size[0] / 5)
    dy = min(0.55 * max(b.size[1] for b in blocks), bowl.size[1] / 5)
    slots = [(0, 0)] if len(blocks) == 1 else [(-dx, 0), (dx, 0)]
    if len(blocks) > 2:
        slots = [(-dx, -dy), (dx, dy), (-dx, dy), (dx, -dy)]

    for i, block in enumerate(blocks):
        ox, oy = slots[i % len(slots)]
        robot.grasp(block)
        robot.place_at(x + ox, y + oy)
