def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    for obj in objects:
        words = set(obj.description.lower().split())
        if {"alphabet", "soup"} <= words or {"tomato", "sauce"} <= words:
            robot.grasp(obj)
            robot.place_on(basket)
