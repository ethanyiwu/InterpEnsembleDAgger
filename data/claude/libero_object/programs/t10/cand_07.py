def program(robot):
    objs = robot.objects()
    basket = max((o for o in objs if "basket" in o.description), key=lambda o: o.size[0] * o.size[1] * o.size[2])
    cans = [o for o in objs if o.description.strip().lower().endswith(" can") or o.description.lower() == "can"]
    gx, gy, _ = robot.gripper_pos()
    cans.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    for can in cans:
        for _ in range(3):
            try:
                robot.grasp(can)
            except Exception:
                continue
            robot.place_on(basket)
            break
