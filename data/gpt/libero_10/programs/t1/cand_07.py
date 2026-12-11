def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if "basket" in o.description.lower())
    for name in ("cream cheese", "butter"):
        obj = next(o for o in objects
                   if name in o.description.lower().replace("_", " "))
        robot.grasp(obj)
        robot.place_on(basket)
