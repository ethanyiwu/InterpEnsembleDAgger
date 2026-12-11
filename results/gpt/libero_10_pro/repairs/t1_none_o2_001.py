def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    cream_cheese = next(o for o in objects
                        if o.category == "cream_cheese"
                        or "cream cheese" in o.description.lower())
    butter = next((o for o in objects
                   if o.category == "butter"
                   or o.description.lower() in ("butter", "butter box")), None)
    if butter is None:
        butter = next(o for o in objects
                      if o.category == "box"
                      and o.description.lower().endswith(" butter box"))

    for obj in (cream_cheese, butter):
        robot.grasp(obj)
        robot.place_on(basket)
