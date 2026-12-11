def program(robot):
    keys = ("tomato", "ketchup")
    basket = next(o for o in robot.objects() if o.category == "basket")
    targets = [o for o in robot.objects()
               if o.category != "basket" and any(k in o.description.lower() for k in keys)]
    g = robot.gripper_pos()
    targets.sort(key=lambda o: math.hypot(o.pos[0] - g[0], o.pos[1] - g[1]))
    for o in targets:
        for _ in range(2):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
