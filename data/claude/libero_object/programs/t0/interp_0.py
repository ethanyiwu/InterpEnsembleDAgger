def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    sauces = [o for o in objs if "sauce" in o.description.lower() or "sauce" in o.category.lower()]
    for s in sauces:
        try:
            robot.grasp(s)
        except PrimitiveError:
            robot.grasp(s)
        robot.place_on(basket)
