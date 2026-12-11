def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    soup = next(o for o in objects if "alphabet soup" in o.description.lower())
    cheese = next(o for o in objects
                  if "cream cheese" in o.description.lower()
                  and "box" in o.description.lower())
    for obj in (soup, cheese):
        robot.grasp(obj)
        robot.place_on(basket)
