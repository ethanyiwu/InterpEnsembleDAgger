def program(robot):
    cool = {"blue", "green", "cyan", "purple", "violet", "teal", "turquoise", "navy", "indigo", "aqua"}
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    target = min(bowls, key=lambda b: 0 if "brown" in b.description.lower().split() else 1)
    blocks = [o for o in objs if o.category == "block"
              and set(o.description.lower().split()) & cool]
    gx, gy, _ = robot.gripper_pos()
    blocks.sort(key=lambda b: math.hypot(b.pos[0] - gx, b.pos[1] - gy))
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(target)
                break
            except PrimitiveError:
                pass
