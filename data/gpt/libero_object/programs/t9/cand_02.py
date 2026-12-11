def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    for obj in objects:
        description = obj.description.lower()
        if obj is not basket and ("tomato" in description or "ketchup" in description):
            robot.grasp(obj)
            robot.place_on(basket)
