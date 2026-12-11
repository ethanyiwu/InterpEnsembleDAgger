def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]
    if not blocks:
        return

    x, y, _ = bowl.pos
    dx = (max(o.size[0] for o in blocks) + 0.004) / 2 if len(blocks) > 1 else 0
    dy = (max(o.size[1] for o in blocks) + 0.004) / 2 if len(blocks) > 2 else 0
    fits = all(((2 * dx + o.size[0]) / bowl.size[0]) ** 2
               + ((2 * dy + o.size[1]) / bowl.size[1]) ** 2 <= 1
               for o in blocks)

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            robot.place_at(x + (1 if i % 2 else -1) * dx,
                           y + (1 if i % 4 >= 2 else -1) * dy)
        else:
            robot.place_on(bowl)
