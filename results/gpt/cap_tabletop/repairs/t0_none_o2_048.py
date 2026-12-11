def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]

    if not blocks:
        return
    if len(blocks) == 1:
        robot.grasp(blocks[0])
        robot.place_on(bowl)
        return

    x, y, _ = bowl.pos
    dx = 0.525 * max(o.size[0] for o in blocks)
    dy = 0.525 * max(o.size[1] for o in blocks)
    offsets = ((-dx, 0), (dx, 0)) if len(blocks) == 2 else (
        (-dx, -dy), (dx, dy), (-dx, dy), (dx, -dy)
    )
    for i, block in enumerate(blocks):
        ox, oy = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + ox, y + oy)
