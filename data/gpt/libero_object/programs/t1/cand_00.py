def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    for obj in objects:
        if "sauce" in obj.description.lower():
            robot.grasp(obj)
            robot.place_on(basket)
