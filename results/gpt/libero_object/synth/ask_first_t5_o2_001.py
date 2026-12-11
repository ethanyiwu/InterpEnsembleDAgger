def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    refrigerated = (
        "orange juice", "ketchup", "salad dressing", "bbq sauce",
        "barbecue sauce", "mustard", "mayonnaise", "milk",
        "cheese", "yogurt", "eggs", "butter",
    )
    for obj in objects:
        name = obj.description.lower().replace("_", " ").replace("-", " ")
        if obj is not basket and any(food in name for food in refrigerated):
            if "peanut butter" not in name:
                robot.grasp(obj)
                robot.place_on(basket)
