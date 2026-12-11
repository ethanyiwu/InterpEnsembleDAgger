def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    sauces = ("sauce", "ketchup", "mustard", "mayonnaise", "salsa", "dressing")
    for obj in objects:
        if any(s in obj.description.lower() for s in sauces):
            robot.grasp(obj)
            robot.place_on(basket)
