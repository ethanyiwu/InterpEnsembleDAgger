def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    sauces = {"sauce", "sauces", "ketchup", "mustard", "mayonnaise", "mayo", "salsa"}
    for obj in objects:
        words = (obj.category + " " + obj.description).lower()
        words = set(words.replace("_", " ").replace("-", " ").split())
        if obj is not basket and words & sauces:
            robot.grasp(obj)
            robot.place_on(basket)
