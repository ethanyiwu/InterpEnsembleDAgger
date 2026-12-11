def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in ("tomato", "ketchup"))]
    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
