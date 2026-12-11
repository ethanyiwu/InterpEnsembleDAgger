def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    fridge_items = (
        "milk", "cream", "cheese", "butter", "yogurt", "juice",
        "soup", "sauce", "egg", "meat", "fish", "chicken",
        "ketchup", "mustard", "mayonnaise", "jam", "jelly", "pickle"
    )
    for obj in objects:
        name = (obj.category + " " + obj.description).lower().replace("_", " ")
        if obj is not basket and any(item in name for item in fridge_items):
            robot.grasp(obj)
            robot.place_on(basket)
