def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    refrigerated = (
        "orange juice", "milk", "cream cheese", "cheese", "yogurt",
        "egg", "eggs", "butter", "ketchup", "salad dressing",
    )
    for obj in objects:
        name = " " + obj.description.lower().replace("_", " ").replace("-", " ") + " "
        if obj is basket or obj.category == "can" or " peanut butter " in name:
            continue
        if obj.category == "cream_cheese" or any(" " + food + " " in name for food in refrigerated):
            robot.grasp(obj)
            robot.place_on(basket)
