def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    products = ("tomato", "ketchup", "bbq sauce", "barbecue sauce", "marinara", "alphabet soup")

    for obj in sorted(objects, key=lambda obj: obj.description.lower()):
        if obj is not basket and any(product in obj.description.lower() for product in products):
            robot.grasp(obj)
            robot.place_on(basket)
