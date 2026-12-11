def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]

    n = len(blocks)
    dx = max((o.size[0] for o in blocks), default=0) + 0.002
    dy = max((o.size[1] for o in blocks), default=0) + 0.002
    rows = 1 if n <= 2 else 2
    fits = (2 * dx / bowl.size[0]) ** 2 + (rows * dy / bowl.size[1]) ** 2 <= 1
    x, y, _ = bowl.pos

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if 2 <= n <= 4 and fits:
            robot.place_at(x + (i % 2 - 0.5) * dx,
                           y + (i // 2 - (rows - 1) / 2) * dy)
        else:
            robot.place_on(bowl)
