def program(robot):
    objs = robot.objects()
    baskets = [o for o in objs if "basket" in (o.category + " " + o.description).lower()]
    if not baskets:
        return
    basket = baskets[0]
    words = ("tomato", "ketchup", "marinara", "pasta sauce")
    targets = [o for o in objs
               if o is not basket and any(w in o.description.lower().split() or w in o.description.lower() for w in words)]
    gx, gy, _ = robot.gripper_pos()
    targets.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
