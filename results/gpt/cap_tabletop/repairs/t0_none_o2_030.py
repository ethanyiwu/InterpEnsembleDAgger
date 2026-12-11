def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]

    x, y, _ = bowl.pos
    for i, block in enumerate(blocks):
        dx = (-0.021, 0.021)[i % 2] if len(blocks) > 1 else 0
        dy = (-0.021, 0.021)[(i // 2) % 2] if len(blocks) > 2 else 0
        robot.grasp(block)
        robot.place_at(x + dx, y + dy)
