def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]
    x, y, _ = bowl.pos
    offset = 0.55 * max(o.size[0] for o in blocks) if len(blocks) == 2 else 0

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if offset:
            robot.place_at(x + (2 * i - 1) * offset, y)
        else:
            robot.place_on(bowl)
