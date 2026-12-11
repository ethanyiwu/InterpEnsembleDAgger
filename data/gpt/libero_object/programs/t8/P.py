def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    for obj in objects:
        if obj is not basket and any(
            word in obj.description.lower()
            for word in ("tomato", "ketchup", "marinara")
        ):
            robot.grasp(obj)
            robot.place_on(basket)
