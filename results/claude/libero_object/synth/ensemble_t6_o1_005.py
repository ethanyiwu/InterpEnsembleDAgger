def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o.category == "carton"
             or any(k in o.description.lower() for k in ("milk", "juice"))]
    for item in items:
        for _ in range(3):
            try:
                robot.grasp(item)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
