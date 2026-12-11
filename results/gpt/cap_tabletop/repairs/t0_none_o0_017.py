def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]
    x, y, _ = bowl.pos
    width = max((o.size[0] for o in blocks), default=0)
    offset = width / 2 + 0.001 if len(blocks) > 1 and bowl.size[0] >= 3 * width else 0
    for i, block in enumerate(blocks):
        robot.grasp(block)
        robot.place_at(x + (-offset if i % 2 == 0 else offset), y)
