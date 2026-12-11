def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]

    x, y, _ = bowl.pos
    dx = max((b.size[0] for b in blocks), default=0) * 0.53
    dy = max((b.size[1] for b in blocks), default=0) * 0.53
    for i, block in enumerate(blocks):
        offset_x = (2 * (i % 2) - 1) * dx if len(blocks) > 1 else 0
        offset_y = (2 * (i // 2 % 2) - 1) * dy if len(blocks) > 2 else 0
        robot.grasp(block)
        robot.place_at(x + offset_x, y + offset_y)
