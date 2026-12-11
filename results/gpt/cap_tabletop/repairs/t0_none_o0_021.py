def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]

    x, y, _ = bowl.pos
    if len(blocks) < 2:
        offsets = [(0, 0)]
    elif len(blocks) == 2:
        offsets = [(-0.024, 0), (0.024, 0)]
    else:
        offsets = [(dx, dy) for dy in (-0.022, 0.022)
                   for dx in (-0.022, 0.022)]

    for i, block in enumerate(blocks):
        dx, dy = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + dx, y + dy)
