def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    cream_cheese = next(o for o in objects if
                        o.category == "cream_cheese" or
                        "cream cheese" in o.description.lower())
    butter = next(o for o in objects if
                  o.category == "butter" or
                  "butter" in o.description.lower())
    for package in (cream_cheese, butter):
        robot.grasp(package)
        robot.place_on(basket)
