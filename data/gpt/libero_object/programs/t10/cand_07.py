def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if "basket" in o.description.lower())
    for obj in objects:
        words = obj.description.lower().split()
        if "can" in words or "canned" in words or obj.category == "can":
            robot.grasp(obj)
            robot.place_on(basket)
