def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]
    if not blocks:
        return

    width = max(max(o.size[:2]) for o in blocks)
    offsets = [(0, 0)]
    if len(blocks) == 2:
        offsets = [(-0.525, 0), (0.525, 0)]
    elif len(blocks) >= 3:
        offsets = [(-0.525, 0.325), (0.525, 0.325), (0, -0.725)]

    x, y, _ = bowl.pos
    for i, block in enumerate(blocks):
        dx, dy = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + dx * width, y + dy * width)
