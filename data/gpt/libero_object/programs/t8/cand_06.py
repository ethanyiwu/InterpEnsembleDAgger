def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    for obj in objects:
        words = (obj.category + " " + obj.description).lower().replace("-", " ").split()
        if obj is not basket and any(
            word.startswith(("tomato", "ketchup", "marinara")) for word in words
        ):
            robot.grasp(obj)
            robot.place_on(basket)
