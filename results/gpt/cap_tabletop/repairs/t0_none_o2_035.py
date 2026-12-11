def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]
    if not blocks:
        return

    offsets = {
        1: [(0, 0)],
        2: [(-0.53, 0), (0.53, 0)],
        3: [(0.72, 0), (-0.33, -0.53), (-0.33, 0.53)],
    }.get(len(blocks), [(a, b) for a in (-0.53, 0.53) for b in (-0.53, 0.53)])
    x, y, _ = bowl.pos
    dx = max(o.size[0] for o in blocks)
    dy = max(o.size[1] for o in blocks)
    for i, block in enumerate(blocks):
        a, b = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + a * dx, y + b * dy)
