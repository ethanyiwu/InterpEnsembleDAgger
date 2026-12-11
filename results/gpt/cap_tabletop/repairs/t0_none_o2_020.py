def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]
    if not blocks:
        return

    slots = {
        1: ((0, 0),),
        2: ((-.5, 0), (.5, 0)),
        3: ((-.7, 0), (.3, -.5), (.3, .5)),
        4: ((-.5, -.5), (-.5, .5), (.5, -.5), (.5, .5)),
    }.get(len(blocks), ())

    w = max(o.size[0] for o in blocks)
    d = max(o.size[1] for o in blocks)
    offsets = [(u * (w + .002), v * (d + .002)) for u, v in slots]
    radius = min(bowl.size[:2]) / 2
    if any(math.hypot(abs(dx) + w / 2, abs(dy) + d / 2) > radius
           for dx, dy in offsets):
        offsets = []

    x, y, _ = bowl.pos
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if offsets:
            dx, dy = offsets[i]
            robot.place_at(x + dx, y + dy)
        else:
            robot.place_on(bowl)
