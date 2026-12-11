def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    products = ("tomato", "ketchup", "marinara", "bbq sauce", "barbecue sauce")
    for obj in sorted(objects, key=lambda obj: obj.description.lower()):
        if obj is not basket and any(word in obj.description.lower() for word in products):
            robot.grasp(obj)
            robot.place_on(basket)
