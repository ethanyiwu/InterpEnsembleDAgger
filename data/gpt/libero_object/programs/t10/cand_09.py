def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if "basket" in o.description.lower())
    for obj in objects:
        if "can" in obj.description.lower().split() or obj.category == "can":
            robot.grasp(obj)
            robot.place_on(basket)
