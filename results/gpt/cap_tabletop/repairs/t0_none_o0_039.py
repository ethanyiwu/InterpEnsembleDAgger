def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]

    x, y, _ = bowl.pos
    dx, dy = 0.18 * bowl.size[0], 0.18 * bowl.size[1]
    if len(blocks) == 1:
        spots = [(x, y)]
    elif len(blocks) == 2:
        spots = [(x - dx, y), (x + dx, y)]
    else:
        spots = [(x + i * dx, y + j * dy) for j in (-1, 1) for i in (-1, 1)]

    for i, block in enumerate(blocks):
        robot.grasp(block)
        robot.place_at(*spots[i % len(spots)])
