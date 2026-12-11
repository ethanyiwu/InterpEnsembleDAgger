def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]
    if not blocks:
        return

    spacing = 1.025 * max(max(o.size[:2]) for o in blocks)
    layouts = {
        1: [(0, 0)],
        2: [(-0.5, 0), (0.5, 0)],
        3: [(-0.5, -1/3), (0.5, -1/3), (0, 2/3)],
        4: [(-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)],
    }
    slots = layouts[min(len(blocks), 4)]
    x, y, _ = bowl.pos
    for i, block in enumerate(blocks):
        dx, dy = slots[i % len(slots)]
        robot.grasp(block)
        robot.place_at(x + dx * spacing, y + dy * spacing)
