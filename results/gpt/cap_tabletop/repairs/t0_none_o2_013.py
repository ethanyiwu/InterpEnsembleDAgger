def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]

    x, y, _ = bowl.pos
    dx, dy, _ = bowl.size
    offsets = [(0, 0), (-1, 0), (1, 0)]
    if len(blocks) >= 3:
        offsets = [(-1, -1), (1, -1), (-1, 1), (1, 1)]
    elif len(blocks) == 2:
        offsets = offsets[1:]

    for i, block in enumerate(blocks):
        sx, sy = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + sx * dx / 6, y + sy * dy / 6)
