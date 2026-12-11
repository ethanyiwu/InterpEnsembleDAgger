def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]

    x, y, _ = bowl.pos
    dx, dy = bowl.size[0] / 6, bowl.size[1] / 6
    slots = [(0, 0)]
    if len(blocks) == 2:
        slots = [(-dx, 0), (dx, 0)]
    elif len(blocks) > 2:
        slots = [(-dx, -dy), (dx, dy), (-dx, dy), (dx, -dy)]

    for i, block in enumerate(blocks):
        ox, oy = slots[i % len(slots)]
        robot.grasp(block)
        robot.place_at(x + ox, y + oy)
