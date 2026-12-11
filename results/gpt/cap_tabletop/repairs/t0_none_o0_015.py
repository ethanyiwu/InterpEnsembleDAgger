def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]

    x, y, _ = bowl.pos
    dx = 0.525 * max((o.size[0] for o in blocks), default=0)
    dy = 0.525 * max((o.size[1] for o in blocks), default=0)
    if len(blocks) < 2 or bowl.size[0] < 4 * dx:
        dx = 0
    if len(blocks) < 3 or bowl.size[1] < 4 * dy:
        dy = 0

    for i, block in enumerate(blocks):
        robot.grasp(block)
        robot.place_at(x + (-dx if i % 2 == 0 else dx),
                       y + (-dy if i % 4 < 2 else dy))
