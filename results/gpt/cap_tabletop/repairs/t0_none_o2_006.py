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
        2: ((-.5, 0), (.5, 0)),
        3: ((-.5, -.375), (.5, -.375), (0, .625)),
        4: ((-.5, -.5), (.5, -.5), (-.5, .5), (.5, .5)),
    }.get(len(blocks), ())
    width = max(max(block.size[:2]) for block in blocks)
    spacing = width + .002
    x, y, _ = bowl.pos
    rx, ry = bowl.size[0] / 2, bowl.size[1] / 2
    fits = offsets and all(
        ((abs(dx) * spacing + width / 2) / rx) ** 2
        + ((abs(dy) * spacing + width / 2) / ry) ** 2 <= 1
        for dx, dy in offsets
    )

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            dx, dy = offsets[i]
            robot.place_at(x + dx * spacing, y + dy * spacing)
        else:
            robot.place_on(bowl)
