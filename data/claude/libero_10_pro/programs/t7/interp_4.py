def program(robot):
    objs = robot.objects()
    gx, gy, _ = robot.gripper_pos()
    basket = [o for o in objs if o.category == "basket" or "basket" in o.description.lower()][0]

    def nearest(pred):
        cands = [o for o in objs if pred(o)]
        return min(cands, key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    soup = nearest(lambda o: "alphabet soup" in o.description.lower())
    cheese = nearest(lambda o: "cream cheese" in o.description.lower() or o.category == "cream_cheese")

    for target in (soup, cheese):
        for attempt in range(3):
            try:
                robot.grasp(target)
                break
            except PrimitiveError:
                if attempt == 2:
                    raise
        robot.place_on(basket)
