def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]

    offsets = {
        1: ((0, 0),),
        2: ((-.17, 0), (.17, 0)),
        3: ((-.17, -.11), (.17, -.11), (0, .23)),
    }.get(len(blocks), ((-.17, -.17), (.17, -.17), (-.17, .17), (.17, .17)))
    x, y, _ = bowl.pos
    width, depth, _ = bowl.size
    for i, block in enumerate(blocks):
        dx, dy = offsets[i % len(offsets)]
        robot.grasp(block)
        robot.place_at(x + dx * width, y + dy * depth)
