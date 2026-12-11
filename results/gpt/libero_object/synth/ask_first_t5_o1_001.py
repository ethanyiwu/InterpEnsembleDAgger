def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    fridge_foods = (
        "butter box", "stick of butter", "cream cheese", "milk carton",
        "milk bottle", "orange juice", "yogurt", "egg carton",
        "bbq sauce", "barbecue sauce", "salad dressing", "ketchup", "mayonnaise",
    )
    for obj in objects:
        name = obj.description.lower().replace("_", " ").replace("-", " ")
        if name in ("butter", "milk", "eggs") or any(food in name for food in fridge_foods):
            robot.grasp(obj)
            robot.place_on(basket)
