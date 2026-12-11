def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]
    if not blocks:
        return

    dx = max(o.size[0] for o in blocks) + 0.002
    dy = max(o.size[1] for o in blocks) + 0.002
    layouts = (
        ((0, 0),),
        ((-0.5, 0), (0.5, 0)),
        ((-0.5, -0.25), (0.5, -0.25), (0, 0.75)),
        ((-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)),
    )
    slots = layouts[min(len(blocks), 4) - 1]
    x, y, _ = bowl.pos
    for i, block in enumerate(blocks):
        sx, sy = slots[i % len(slots)]
        robot.grasp(block)
        robot.place_at(x + sx * dx, y + sy * dy)
