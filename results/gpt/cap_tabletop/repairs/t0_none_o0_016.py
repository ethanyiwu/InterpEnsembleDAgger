def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]
    if not blocks:
        return

    step = max(max(o.size[:2]) for o in blocks) + 0.002
    offsets = {
        1: [(0, 0)],
        2: [(-0.5, 0), (0.5, 0)],
        3: [(-0.5, -1/3), (0.5, -1/3), (0, 2/3)],
    }.get(len(blocks), [(-0.5, -0.5), (0.5, 0.5), (-0.5, 0.5), (0.5, -0.5)])

    x, y, _ = bowl.pos
    for i, block in enumerate(blocks):
        dx, dy = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + dx * step, y + dy * step)
