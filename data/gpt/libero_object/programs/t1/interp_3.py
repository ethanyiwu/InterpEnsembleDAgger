def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    sauces = {
        "sauce", "sauces", "ketchup", "mustard", "mayonnaise", "mayo",
        "salsa", "pesto", "gravy", "marinara", "sriracha", "aioli",
        "hollandaise", "béchamel", "bechamel", "applesauce", "teriyaki"
    }
    for obj in objects:
        words = (obj.description + " " + obj.category).lower()
        words = words.replace("_", " ").replace("-", " ").split()
        if obj is not basket and sauces.intersection(words):
            robot.grasp(obj)
            robot.place_on(basket)
