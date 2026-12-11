def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    for obj in objects:
        description = obj.description.lower()
        if (obj.category == "cream_cheese"
                or "cream cheese" in description
                or "butter" in description):
            robot.grasp(obj)
            robot.place_on(basket)
