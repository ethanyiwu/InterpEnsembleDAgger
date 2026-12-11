def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    fridge_foods = (
        "cream cheese", "butter", "milk", "orange juice", "yogurt",
        "eggs", "salad dressing", "ketchup", "mustard", "mayonnaise",
    )
    for obj in objects:
        name = f" {obj.category} {obj.description} ".lower().replace("_", " ")
        if obj.category != "can" and " peanut butter " not in name:
            if any(f" {food} " in name for food in fridge_foods):
                robot.grasp(obj)
                robot.place_on(basket)
