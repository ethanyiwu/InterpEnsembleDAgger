def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    for o in objs:
        if o.category == "basket" or o.category == "can":
            continue
        cold = (o.category in ("cream_cheese", "carton")
                or (o.category == "box" and "butter" in o.description.lower()))
        if not cold:
            continue
        try:
            robot.grasp(o)
        except PrimitiveError:
            continue
        robot.place_on(basket)
