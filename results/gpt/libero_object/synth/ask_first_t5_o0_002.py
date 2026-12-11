def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    refrigerated = (
        "cream cheese", "butter", "milk", "orange juice", "yogurt", "eggs",
        "pudding", "salad dressing", "bbq sauce", "barbecue sauce",
        "ketchup", "mustard", "mayonnaise",
    )
    for obj in objects:
        name = f"{obj.category} {obj.description}".lower().replace("_", " ")
        if obj.category != "can" and "peanut butter" not in name:
            if any(food in name for food in refrigerated):
                robot.grasp(obj)
                robot.place_on(basket)
