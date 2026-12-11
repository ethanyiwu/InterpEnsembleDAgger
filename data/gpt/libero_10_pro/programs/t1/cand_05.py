def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    for obj in objects:
        name = obj.description.lower().replace("_", " ").replace("-", " ")
        if "cream cheese" in name or "butter" in name.split():
            robot.grasp(obj)
            robot.place_on(basket)
