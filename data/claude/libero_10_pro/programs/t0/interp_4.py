def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    tomato_kw = ("tomato", "ketchup", "marinara", "salsa")
    soup_kw = ("soup",)
    targets = [o for o in objs if o.category != "basket" and
               any(k in o.description.lower() for k in tomato_kw + soup_kw)]
    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
                break
            except PrimitiveError:
                continue
        else:
            continue
        robot.place_on(basket)
