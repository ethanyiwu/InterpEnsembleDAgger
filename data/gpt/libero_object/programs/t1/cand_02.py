def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    for obj in objects:
        if any(s in obj.description.lower() for s in
               ("sauce", "ketchup", "mustard", "mayonnaise", "salsa", "dressing")):
            robot.grasp(obj)
            robot.place_on(basket)
