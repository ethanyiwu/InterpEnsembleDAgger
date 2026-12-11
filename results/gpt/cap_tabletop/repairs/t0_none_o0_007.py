def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]

    if 2 <= len(blocks) <= 4:
        dx = 0.525 * max(o.size[0] for o in blocks)
        dy = 0.525 * max(o.size[1] for o in blocks)
        offsets = [(-dx, 0), (dx, 0)] if len(blocks) == 2 else [
            (-dx, -dy), (dx, -dy), (-dx, dy), (dx, dy)
        ]
        placements = list(zip(blocks, offsets))
        if all(((2 * abs(x) + o.size[0]) / bowl.size[0]) ** 2
               + ((2 * abs(y) + o.size[1]) / bowl.size[1]) ** 2 < 1
               for o, (x, y) in placements):
            for o, (x, y) in placements:
                robot.grasp(o)
                robot.place_at(bowl.pos[0] + x, bowl.pos[1] + y)
            return

    for o in blocks:
        robot.grasp(o)
        robot.place_on(bowl)
