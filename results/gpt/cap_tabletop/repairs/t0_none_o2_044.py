def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]

    offsets = [(0, 0)]
    if len(blocks) == 2:
        offsets = [(-1, 0), (1, 0)]
    elif len(blocks) > 2:
        offsets = [(-1, -1), (1, 1), (-1, 1), (1, -1)]

    x, y, _ = bowl.pos
    dx, dy, _ = bowl.size
    for i, block in enumerate(blocks):
        u, v = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + u * dx / 6, y + v * dy / 6)
