def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    soup = next(o for o in objs if o.category == "can" and "soup" in o.description.lower())
    cheese = next(o for o in objs if o.category == "cream_cheese" or "cream cheese" in o.description.lower())
    for o in (soup, cheese):
        robot.grasp(o)
        robot.place_on(basket)
