def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]

    x, y, _ = bowl.pos
    dx = 0.18 * bowl.size[0] if len(blocks) > 1 else 0
    dy = 0.18 * bowl.size[1] if len(blocks) > 2 else 0
    for i, block in enumerate(blocks):
        robot.grasp(block)
        robot.place_at(x + (-1, 1)[i % 2] * dx,
                       y + (-1, 1)[(i // 2) % 2] * dy)
