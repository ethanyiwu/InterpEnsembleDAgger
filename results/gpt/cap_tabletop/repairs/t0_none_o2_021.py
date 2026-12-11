def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]

    slots = {
        2: [(-0.17, 0), (0.17, 0)],
        3: [(-0.17, 0.12), (0.17, 0.12), (0, -0.23)],
        4: [(-0.17, -0.17), (0.17, -0.17), (-0.17, 0.17), (0.17, 0.17)],
    }.get(len(blocks))
    x, y, _ = bowl.pos
    width, depth, _ = bowl.size
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if slots is None:
            robot.place_on(bowl)
        else:
            u, v = slots[i]
            robot.place_at(x + u * width, y + v * depth)
