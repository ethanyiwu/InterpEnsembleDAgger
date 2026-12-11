def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    fridge_foods = ("butter", "cheese", "milk", "juice", "yogurt",
                    "cream", "egg", "meat", "chicken", "fish")
    for obj in objects:
        if obj.category != "can" and any(
            food in obj.description.lower() for food in fridge_foods
        ):
            robot.grasp(obj)
            robot.place_on(basket)
