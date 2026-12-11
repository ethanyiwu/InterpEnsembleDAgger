def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]

    x, y, _ = bowl.pos
    width, depth, _ = bowl.size
    dx = 0.17 * width if len(blocks) > 1 else 0
    dy = 0.17 * depth if len(blocks) > 2 else 0
    offsets = ((-dx, -dy), (dx, -dy), (-dx, dy), (dx, dy))

    for i, block in enumerate(blocks):
        ox, oy = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + ox, y + oy)
