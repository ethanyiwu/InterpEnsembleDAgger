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
    offset = max(max(o.size[:2]) for o in blocks) / 2 + 0.002
    columns = (-offset, offset) if len(blocks) > 1 else (0,)
    rows = (-offset, offset) if len(blocks) > 2 else (0,)
    slots = [(x + dx, y + dy) for dy in rows for dx in columns]

    for i, block in enumerate(blocks):
        robot.grasp(block)
        robot.place_at(*slots[i % len(slots)])
