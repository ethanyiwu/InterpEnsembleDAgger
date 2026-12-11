def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]

    x, y, _ = bowl.pos
    dx = max((o.size[0] for o in blocks), default=0) / 2 + 0.002
    dy = max((o.size[1] for o in blocks), default=0) / 2 + 0.002
    for i, block in enumerate(blocks):
        offset_x = (-dx, dx)[i % 2] if len(blocks) > 1 else 0
        offset_y = (-dy, dy)[(i // 2) % 2] if len(blocks) > 2 else 0
        robot.grasp(block)
        robot.place_at(x + offset_x, y + offset_y)
