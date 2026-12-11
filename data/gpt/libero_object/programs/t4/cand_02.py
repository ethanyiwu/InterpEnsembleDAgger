def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    fridge_foods = ("milk", "butter", "cheese", "yogurt", "yoghurt",
                    "juice", "eggs", "bacon", "raw chicken", "fresh meat")
    for obj in objects:
        if obj.category == "can" or obj is basket:
            continue
        if any(food in obj.description.lower() for food in fridge_foods):
            for _ in range(3):
                try:
                    robot.grasp(obj)
                except PrimitiveError:
                    continue
                robot.place_on(basket)
                break
