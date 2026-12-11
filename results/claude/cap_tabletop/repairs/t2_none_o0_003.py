def program(robot):
    cool = ("blue", "green", "cyan", "purple", "violet", "teal", "turquoise", "navy", "indigo", "aqua")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "brown" in o.description)
    bx, by = bowl.pos[0], bowl.pos[1]
    offsets = [(0.0, -0.025), (0.0, 0.025), (-0.025, 0.0), (0.025, 0.0)]
    targets = [o for o in objs if o.category == "block" and any(c in o.description.lower() for c in cool)]
    for i, o in enumerate(targets):
        for _ in range(3):
            try:
                robot.grasp(o)
                if i == 0:
                    robot.place_on(bowl)
                else:
                    dx, dy = offsets[(i - 1) % len(offsets)]
                    robot.place_at(bx + dx, by + dy)
                break
            except PrimitiveError:
                continue
