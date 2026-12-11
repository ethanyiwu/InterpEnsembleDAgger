def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    blocks = [o for o in objects if o.category == "block"
              and {"red", "orange", "yellow"}.intersection(o.description.lower().split())]

    x, y, _ = bowl.pos
    for i, block in enumerate(blocks):
        dx = 0 if len(blocks) == 1 else (i % 2 - 0.5) * block.size[0]
        dy = 0 if len(blocks) <= 2 else (i // 2 % 2 - 0.5) * block.size[1]
        robot.grasp(block)
        robot.place_at(x + dx, y + dy)
