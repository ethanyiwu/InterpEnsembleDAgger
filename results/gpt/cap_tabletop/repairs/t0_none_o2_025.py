def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]

    x, y, _ = bowl.pos
    dx, dy, _ = bowl.size
    slots = {
        2: [(-0.17, 0), (0.17, 0)],
        3: [(-0.17, -0.11), (0.17, -0.11), (0, 0.23)],
    }.get(len(blocks))

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if slots:
            u, v = slots[i]
            robot.place_at(x + u * dx, y + v * dy)
        else:
            robot.place_on(bowl)
