def program(robot):
    objects = robot.objects()
    basket = [obj for obj in objects if obj.category == "basket"][0]
    for obj in objects:
        if obj.category == "can":
            robot.grasp(obj)
            robot.place_on(basket)
