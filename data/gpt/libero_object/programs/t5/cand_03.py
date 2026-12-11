def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    fridge_items = ("milk", "juice", "cheese", "butter", "yogurt", "eggs")
    for obj in objects:
        description = obj.description.lower()
        if (obj.category not in ("basket", "can")
                and "peanut butter" not in description
                and any(item in description for item in fridge_items)):
            robot.grasp(obj)
            robot.place_on(basket)
