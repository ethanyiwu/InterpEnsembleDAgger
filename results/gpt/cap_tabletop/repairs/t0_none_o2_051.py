def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]

    x, y, _ = bowl.pos
    half = max((max(o.size[:2]) for o in blocks), default=0) / 2
    offset = half + 0.002
    row = offset if len(blocks) > 2 else 0
    spread = 2 <= len(blocks) <= 4 and (
        (2 * (offset + half) / bowl.size[0]) ** 2
        + (2 * (row + half) / bowl.size[1]) ** 2 <= 1
    )

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if spread:
            robot.place_at(x + (2 * (i % 2) - 1) * offset,
                           y + (2 * (i // 2) - 1) * row)
        else:
            robot.place_on(bowl)
