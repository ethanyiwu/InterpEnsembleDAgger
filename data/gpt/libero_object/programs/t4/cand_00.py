def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    cold_foods = ("milk", "butter", "cheese", "yogurt", "yoghurt",
                  "cream", "juice", "egg", "tofu", "fresh meat",
                  "chicken", "beef", "pork", "fresh fish")
    for obj in objects:
        name = (obj.category + " " + obj.description).lower()
        if obj is not basket and obj.category != "can":
            if any(food in name for food in cold_foods):
                robot.grasp(obj)
                robot.place_on(basket)
