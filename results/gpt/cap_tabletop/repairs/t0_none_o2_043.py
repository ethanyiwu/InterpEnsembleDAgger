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
    dx = min(1.05 * max(o.size[0] for o in blocks), bowl.size[0] / 3)
    dy = min(1.05 * max(o.size[1] for o in blocks), bowl.size[1] / 3)
    layouts = (
        ((0, 0),),
        ((-0.5, 0), (0.5, 0)),
        ((-0.5, -0.31), (0.5, -0.31), (0, 0.69)),
        ((-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)),
    )
    offsets = layouts[min(len(blocks), 4) - 1]
    for i, block in enumerate(blocks):
        ox, oy = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + ox * dx, y + oy * dy)
