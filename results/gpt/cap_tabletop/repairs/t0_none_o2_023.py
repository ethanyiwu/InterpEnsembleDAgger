def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]
    if not blocks:
        return

    x, y, _ = bowl.pos
    dx = max(o.size[0] for o in blocks) / 2
    dy = max(o.size[1] for o in blocks) / 2
    sx = dx + 0.002 if len(blocks) > 1 else 0
    sy = dy + 0.002 if len(blocks) > 2 else 0
    fits = ((dx + sx) / (bowl.size[0] / 2)) ** 2 + (
        (dy + sy) / (bowl.size[1] / 2)
    ) ** 2 < 1

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits and i < 4:
            robot.place_at(x + (-sx if i % 2 == 0 else sx),
                           y + (-sy if i < 2 else sy))
        else:
            robot.place_on(bowl)
