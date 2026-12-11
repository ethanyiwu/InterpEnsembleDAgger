def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]
    x, y, _ = bowl.pos
    dx = 0.52 * max((o.size[0] for o in blocks), default=0)
    dy = 0.52 * max((o.size[1] for o in blocks), default=0)
    spots = {
        1: [(0, 0)],
        2: [(-dx, 0), (dx, 0)],
        3: [(-dx, dy), (dx, dy), (0, -dy)],
        4: [(-dx, -dy), (dx, -dy), (-dx, dy), (dx, dy)],
    }.get(len(blocks))
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if spots is None:
            robot.place_on(bowl)
        else:
            ox, oy = spots[i]
            robot.place_at(x + ox, y + oy)
