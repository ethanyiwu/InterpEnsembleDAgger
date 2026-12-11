def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]

    x, y, _ = bowl.pos
    count = len(blocks)
    radius = 0.24 * min(bowl.size[:2]) if count > 1 else 0
    start = math.pi / 4 if count == 4 else math.pi / 2

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if count <= 4:
            angle = start + 2 * math.pi * i / count
            robot.place_at(x + radius * math.cos(angle),
                           y + radius * math.sin(angle))
        else:
            robot.place_on(bowl)
