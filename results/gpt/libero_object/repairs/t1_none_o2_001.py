def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    sauces = ("sauce", "ketchup", "mustard", "mayonnaise", "salsa", "dressing")
    for obj in objects:
        if obj is not basket and any(name in obj.description.lower() for name in sauces):
            robot.grasp(obj)
            robot.place_on(basket)
