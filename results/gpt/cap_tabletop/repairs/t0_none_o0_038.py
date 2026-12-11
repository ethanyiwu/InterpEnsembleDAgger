def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]
    if not blocks:
        return

    x, y, _ = bowl.pos
    offset = max(max(o.size[:2]) for o in blocks) / 2 + 0.001
    slots = {
        1: [(0, 0)],
        2: [(-1, 0), (1, 0)],
        3: [(-1, -1), (1, -1), (0, 1)],
        4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
    }.get(len(blocks))

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if slots and (len(blocks) == 1 or 5.7 * offset <= min(bowl.size[:2])):
            dx, dy = slots[i]
            robot.place_at(x + dx * offset, y + dy * offset)
        else:
            robot.place_on(bowl)
