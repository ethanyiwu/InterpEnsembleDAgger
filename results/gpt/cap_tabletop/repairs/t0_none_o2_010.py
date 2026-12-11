def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm_colors = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm_colors.intersection(o.description.lower().split())]

    x, y, _ = bowl.pos
    if len(blocks) == 2:
        offset = (blocks[0].size[0] + blocks[1].size[0]) / 4 + 0.002

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if len(blocks) == 2:
            robot.place_at(x + (2 * i - 1) * offset, y)
        else:
            robot.place_on(bowl)
