def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    drinks = ("milk", "juice", "soda", "cola", "beer", "wine",
              "water", "lemonade", "iced tea", "smoothie")
    foods = ("cheese", "butter", "yogurt", "cream", "egg", "meat",
             "chicken", "beef", "pork", "fish", "salmon", "shrimp",
             "tofu", "lettuce", "spinach", "broccoli", "carrot",
             "cucumber", "pepper", "tomato", "apple", "orange",
             "grape", "berry", "berries", "melon", "mushroom",
             "mayonnaise", "ketchup", "mustard", "leftovers")
    for obj in objects:
        if obj is basket:
            continue
        name = (obj.category + " " + obj.description).lower()
        name = " " + name.replace("_", " ").replace("-", " ") + " "
        cold_drink = any(word in name for word in drinks)
        canned = obj.category == "can" or "canned" in name
        if cold_drink or (not canned and any(word in name for word in foods)):
            robot.grasp(obj)
            robot.place_on(basket)
