def program(robot):
    sunny = {"yellow", "orange", "gold", "golden", "amber"}
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "blue" in o.description.lower().split()]
    if not bowls:
        return
    bowl = bowls[0]
    targets = [o for o in objs
               if o.category == "block" and sunny & set(o.description.lower().split())]
    gx, gy, _ = robot.gripper_pos()
    targets.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    for blk in targets:
        attempts = 0
        while attempts < 3:
            attempts += 1
            try:
                robot.grasp(blk)
            except PrimitiveError:
                continue
            robot.place_on(bowl)
            break
