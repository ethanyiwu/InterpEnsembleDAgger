def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]
    x, y, _ = bowl.pos
    dx = 0.55 * max((o.size[0] for o in blocks), default=0)
    dy = 0.55 * max((o.size[1] for o in blocks), default=0)
    slots = ((-dx, 0), (dx, 0)) if len(blocks) == 2 else (
        (-dx, -dy), (dx, dy), (-dx, dy), (dx, -dy)
    )
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if len(blocks) == 1 or i >= len(slots):
            robot.place_on(bowl)
        else:
            ox, oy = slots[i]
            robot.place_at(x + ox, y + oy)
