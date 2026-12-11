def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]
    if not blocks:
        return

    spacing = 1.05 * max(max(o.size[:2]) for o in blocks)
    offsets = {
        1: [(0, 0)],
        2: [(-0.5, 0), (0.5, 0)],
        3: [(-0.5, -0.36), (0.5, -0.36), (0, 0.64)],
    }.get(len(blocks), [(-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)])

    x, y, _ = bowl.pos
    for i, block in enumerate(blocks):
        dx, dy = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + dx * spacing, y + dy * spacing)
