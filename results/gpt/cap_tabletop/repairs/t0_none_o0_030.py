def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]

    x, y, _ = bowl.pos
    dx = 0.18 * bowl.size[0]
    dy = 0.18 * bowl.size[1] if len(blocks) > 2 else 0

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if len(blocks) == 1 or i >= 4:
            robot.place_on(bowl)
        else:
            robot.place_at(x + (-dx if i % 2 == 0 else dx),
                           y + (-dy if i < 2 else dy))
