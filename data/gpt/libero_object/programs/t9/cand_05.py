def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    for obj in objects:
        words = set(obj.description.lower().replace("-", " ").split())
        if obj is not basket and words & {"tomato", "tomatoes", "ketchup", "marinara"}:
            robot.grasp(obj)
            robot.place_on(basket)
