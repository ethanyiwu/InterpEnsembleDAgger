def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    cheese = next(o for o in objects
                  if o.category == "cream_cheese" or "cream cheese" in o.description.lower())
    butter = next(o for o in objects if "butter" in o.description.lower())
    for obj in (cheese, butter):
        robot.grasp(obj)
        robot.place_on(basket)
