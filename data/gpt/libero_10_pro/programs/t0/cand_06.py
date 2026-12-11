def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    for obj in objects:
        words = set(obj.description.lower().split())
        if obj.category == "can" and (
            {"alphabet", "soup"} <= words or {"tomato", "sauce"} <= words
        ):
            robot.grasp(obj)
            robot.place_on(basket)
