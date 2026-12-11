def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    sauces = (
        "sauce", "ketchup", "mustard", "mayonnaise", "mayo",
        "salsa", "pesto", "gravy", "sriracha", "aioli",
        "salad dressing", "chutney", "hollandaise", "béchamel"
    )
    for obj in objects:
        if obj is not basket and any(s in obj.description.lower() for s in sauces):
            robot.grasp(obj)
            robot.place_on(basket)
