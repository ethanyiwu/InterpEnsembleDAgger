def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    for obj in objects:
        if "sauce" in obj.description.lower():
            robot.grasp(obj)
            robot.place_on(basket)
