def program(robot):
    cool = {"blue", "green", "cyan", "purple", "violet", "teal", "turquoise", "navy", "indigo", "aqua"}
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    target = min(bowls, key=lambda b: 0 if "brown" in b.description.lower() else 1)
    picks = [o for o in objs if o.category == "block"
             and cool & set(o.description.lower().split())]
    gx, gy, _ = robot.gripper_pos()
    picks.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    for o in picks:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(target)
                break
            except PrimitiveError:
                pass
