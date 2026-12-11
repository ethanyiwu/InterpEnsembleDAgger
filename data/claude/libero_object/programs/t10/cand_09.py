def program(robot):
    objs = robot.objects()
    basket = max(objs, key=lambda o: ("basket" in o.description) * 10 + o.size[0] * o.size[1] * o.size[2])
    cans = [o for o in objs if o is not basket and o.description.strip().lower().endswith("can")]
    gx, gy, _ = robot.gripper_pos()
    cans.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    for can in cans:
        for attempt in range(3):
            try:
                robot.grasp(can)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
