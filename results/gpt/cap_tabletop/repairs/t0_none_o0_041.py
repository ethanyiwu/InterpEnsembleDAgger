def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]

    x, y, _ = bowl.pos
    dx, dy, _ = bowl.size
    slots = [(0, 0)]
    if len(blocks) == 2:
        slots = [(-1, 0), (1, 0)]
    elif len(blocks) > 2:
        slots = [(-1, -1), (1, 1), (-1, 1), (1, -1)]

    for i, block in enumerate(blocks):
        sx, sy = slots[i % len(slots)]
        robot.grasp(block)
        robot.place_at(x + 0.18 * dx * sx, y + 0.18 * dy * sy)
