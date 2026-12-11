def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    for obj in objects:
        name = obj.description.lower()
        if obj is not basket and ("tomato" in name or "ketchup" in name):
            robot.grasp(obj)
            robot.place_on(basket)
