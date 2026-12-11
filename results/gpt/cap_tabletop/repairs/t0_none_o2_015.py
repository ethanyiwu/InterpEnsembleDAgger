def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]
    if not blocks:
        return

    x, y, _ = bowl.pos
    d = 0.55 * max(max(o.size[:2]) for o in blocks)
    slots = [(0, 0)]
    if len(blocks) == 2:
        slots = [(-d, 0), (d, 0)]
    elif len(blocks) > 2:
        slots = [(-d, -d), (d, d), (-d, d), (d, -d)]

    for i, block in enumerate(blocks):
        dx, dy = slots[i % len(slots)]
        robot.grasp(block)
        robot.place_at(x + dx, y + dy)
