def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]

    x, y, _ = bowl.pos
    d = 0.18 * min(bowl.size[:2])
    if len(blocks) == 1:
        spots = [(0, 0)]
    elif len(blocks) == 2:
        spots = [(-d, 0), (d, 0)]
    else:
        spots = [(-d, -0.7 * d), (d, -0.7 * d), (0, 1.4 * d)]

    for i, block in enumerate(blocks):
        dx, dy = spots[i % len(spots)]
        robot.grasp(block)
        robot.place_at(x + dx, y + dy)
