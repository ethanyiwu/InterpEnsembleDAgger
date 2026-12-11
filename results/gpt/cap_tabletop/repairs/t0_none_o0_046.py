def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]

    offsets = [(0, 0)]
    if len(blocks) == 2:
        offsets = [(-0.18, 0), (0.18, 0)]
    elif len(blocks) > 2:
        offsets = [(-0.17, -0.17), (0.17, 0.17), (-0.17, 0.17), (0.17, -0.17)]

    x, y, _ = bowl.pos
    width, depth, _ = bowl.size
    for i, block in enumerate(blocks):
        dx, dy = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + dx * width, y + dy * depth)
