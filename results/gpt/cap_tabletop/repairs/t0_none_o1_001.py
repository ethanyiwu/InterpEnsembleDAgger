def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    blocks = [o for o in objects if o.category == "block"
              and {"red", "orange", "yellow", "pink"}.intersection(o.description.lower().split())]

    x, y, _ = bowl.pos
    dx, dy = bowl.size[0] / 6, bowl.size[1] / 6
    slots = [(-dx, -dy), (dx, dy), (-dx, dy), (dx, -dy)]
    if len(blocks) == 1:
        slots = [(0, 0)]

    for i, block in enumerate(blocks):
        ox, oy = slots[i % len(slots)]
        robot.grasp(block)
        robot.place_at(x + ox, y + oy)
