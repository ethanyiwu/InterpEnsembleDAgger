def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    blocks = [o for o in objects if o.category == "block"
              and {"red", "orange", "yellow", "pink"}.intersection(o.description.lower().split())]
    x, y, _ = bowl.pos
    pitch = max((max(o.size[:2]) for o in blocks), default=0) + 0.002
    slots = {
        2: [(-0.5, 0), (0.5, 0)],
        3: [(-0.5, -0.375), (0.5, -0.375), (0, 0.625)],
        4: [(-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)],
    }.get(len(blocks))

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if slots and 2 * pitch <= min(bowl.size[:2]):
            dx, dy = slots[i]
            robot.place_at(x + dx * pitch, y + dy * pitch)
        else:
            robot.place_on(bowl)
