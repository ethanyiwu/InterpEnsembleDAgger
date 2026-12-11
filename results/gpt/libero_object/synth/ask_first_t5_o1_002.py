def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    refrigerated = (
        "butter box", "stick of butter", "cream cheese", "milk carton",
        "milk bottle", "orange juice", "yogurt", "egg carton",
        "salad dressing", "ketchup", "mayonnaise", "sour cream",
    )
    for obj in objects:
        name = obj.description.lower().replace("_", " ").replace("-", " ")
        if name in ("butter", "milk", "eggs") or any(food in name for food in refrigerated):
            robot.grasp(obj)
            robot.place_on(basket)
