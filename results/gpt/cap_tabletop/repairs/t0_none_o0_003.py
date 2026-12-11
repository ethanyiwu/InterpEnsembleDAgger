def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]

    x, y, _ = bowl.pos
    dx, dy, _ = bowl.size
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if 2 <= len(blocks) <= 4:
            offset_x = 0.17 * dx * (1 if i % 2 else -1)
            offset_y = 0 if len(blocks) == 2 else 0.17 * dy * (1 if i >= 2 else -1)
            robot.place_at(x + offset_x, y + offset_y)
        else:
            robot.place_on(bowl)
