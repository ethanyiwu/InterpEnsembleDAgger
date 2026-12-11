def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    soup = next(o for o in objects
                if o.category == "can" and "alphabet" in o.description.lower())
    cheese = next(o for o in objects if o.category == "cream_cheese")
    for obj in (soup, cheese):
        robot.grasp(obj)
        robot.place_on(basket)
