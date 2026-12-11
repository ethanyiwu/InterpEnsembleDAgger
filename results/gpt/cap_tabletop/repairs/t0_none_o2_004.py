def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    blocks = [o for o in objects if o.category == "block"
              and {"red", "orange", "yellow", "pink"} & set(o.description.lower().split())]
    offsets = {
        1: [(0, 0)],
        2: [(-1, 0), (1, 0)],
    }.get(len(blocks), [(-1, -1), (1, 1), (-1, 1), (1, -1)])
    x, y, _ = bowl.pos
    for i, block in enumerate(blocks):
        dx, dy = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + 0.021 * dx, y + 0.021 * dy)
