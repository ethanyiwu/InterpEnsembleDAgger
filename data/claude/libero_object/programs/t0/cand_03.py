def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket" or "basket" in o.description.lower())
    keys = ("sauce", "ketchup", "dressing")
    sauces = [o for o in objs if o is not basket and any(k in o.description.lower() for k in keys)]
    gx, gy, _ = robot.gripper_pos()
    sauces.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    for s in sauces:
        for _ in range(3):
            try:
                robot.grasp(s)
                break
            except PrimitiveError:
                continue
        else:
            continue
        robot.place_on(basket)
