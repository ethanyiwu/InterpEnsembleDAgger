def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    for obj in objects:
        words = obj.description.lower().split()
        if ({"alphabet", "soup"} <= set(words) or
                {"tomato", "sauce"} <= set(words)):
            robot.grasp(obj)
            robot.place_on(basket)
