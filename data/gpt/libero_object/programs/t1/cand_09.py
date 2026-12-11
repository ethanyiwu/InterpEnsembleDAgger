def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    sauce_names = {"sauce", "sauces", "ketchup", "mustard", "mayonnaise", "mayo", "salsa"}
    for obj in objects:
        words = set(obj.description.lower().replace("-", " ").split())
        if obj is not basket and (obj.category.lower() in sauce_names or words & sauce_names):
            robot.grasp(obj)
            robot.place_on(basket)
