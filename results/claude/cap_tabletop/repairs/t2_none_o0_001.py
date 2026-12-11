def program(robot):
    cool = ("blue", "green", "cyan", "purple", "violet", "teal", "turquoise", "navy", "indigo", "aqua")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "brown" in o.description)
    blocks = [o for o in objs if o.category == "block" and any(c in o.description.lower() for c in cool)]
    n = len(blocks)
    bx, by = bowl.pos[0], bowl.pos[1]
    r = min(bowl.size[0], bowl.size[1]) / 4
    for i, o in enumerate(blocks):
        for _ in range(3):
            try:
                robot.grasp(o)
                if n == 1:
                    robot.place_on(bowl)
                else:
                    a = 2 * math.pi * i / n
                    robot.place_at(bx + r * math.cos(a), by + r * math.sin(a))
                break
            except PrimitiveError:
                continue
