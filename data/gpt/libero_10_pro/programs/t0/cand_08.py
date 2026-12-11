def program(robot):
    objects = robot.objects()
    basket = [o for o in objects if o.category == "basket"][0]
    for obj in objects:
        words = set(obj.description.lower().split())
        if {"alphabet", "soup"} <= words or {"tomato", "sauce"} <= words:
            robot.grasp(obj)
            robot.place_on(basket)
