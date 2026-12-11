def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    cream_cheese = next(
        o for o in objects
        if o.category == "cream_cheese" or "cream cheese" in o.description.lower()
    )
    butter = next(
        o for o in objects
        if "butter" in o.description.lower()
        and "peanut" not in o.description.lower()
    )
    for obj in (cream_cheese, butter):
        robot.grasp(obj)
        robot.place_on(basket)
