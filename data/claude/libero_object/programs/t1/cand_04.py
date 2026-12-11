def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("sauce", "ketchup", "dressing", "mayo")
    sauces = [o for o in objs if o is not basket and
              any(k in o.description.lower() for k in keys)]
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
