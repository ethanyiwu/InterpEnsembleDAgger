def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    sauce_labels = {"sauce", "sauces", "ketchup", "mustard", "mayonnaise", "mayo", "salsa"}
    for obj in objects:
        words = set(obj.description.lower().replace("-", " ").split())
        if obj is not basket and (obj.category.lower() in sauce_labels or words & sauce_labels):
            robot.grasp(obj)
            robot.place_on(basket)
