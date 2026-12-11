def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    soup = next(o for o in objects if "alphabet" in o.description.lower()
                and "soup" in o.description.lower())
    cheese = next(o for o in objects if o.category == "cream_cheese"
                  or "cream cheese" in o.description.lower())
    for obj in (soup, cheese):
        robot.grasp(obj)
        robot.place_on(basket)
