def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    sauce_words = {"sauce", "sauces", "ketchup", "mustard", "mayonnaise", "salsa"}
    for obj in objects:
        words = set(obj.description.lower().replace("-", " ").split())
        if obj != basket and words & sauce_words:
            robot.grasp(obj)
            robot.place_on(basket)
