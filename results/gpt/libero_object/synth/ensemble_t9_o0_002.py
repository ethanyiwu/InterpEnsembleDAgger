def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    labels = ("alphabet soup", "bbq sauce", "barbecue sauce", "ketchup", "marinara", "tomato")
    for obj in sorted(objects, key=lambda obj: obj.description.lower()):
        if obj is not basket and any(label in obj.description.lower() for label in labels):
            robot.grasp(obj)
            robot.place_on(basket)
