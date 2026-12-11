def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]

    x, y, _ = bowl.pos
    width, depth, _ = bowl.size
    if len(blocks) <= 1:
        offsets = [(0, 0)]
    elif len(blocks) == 2:
        offsets = [(-0.17, 0), (0.17, 0)]
    elif len(blocks) == 3:
        offsets = [(0, 0.23), (-0.17, -0.12), (0.17, -0.12)]
    else:
        offsets = [(dx, dy) for dx in (-0.17, 0.17) for dy in (-0.17, 0.17)]

    for i, block in enumerate(blocks):
        dx, dy = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + dx * width, y + dy * depth)
