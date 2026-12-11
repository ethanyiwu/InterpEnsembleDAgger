def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]

    x, y, _ = bowl.pos
    dx, dy = bowl.size[0] / 6, bowl.size[1] / 6
    if len(blocks) == 1:
        offsets = [(0, 0)]
    elif len(blocks) == 2:
        offsets = [(-dx, 0), (dx, 0)]
    else:
        offsets = [(-dx, -dy), (dx, dy), (-dx, dy), (dx, -dy)]

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if i < len(offsets):
            ox, oy = offsets[i]
            robot.place_at(x + ox, y + oy)
        else:
            robot.place_on(bowl)
