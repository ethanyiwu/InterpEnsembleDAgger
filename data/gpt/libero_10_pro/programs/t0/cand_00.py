def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    for name in ("alphabet soup", "tomato sauce"):
        obj = next(o for o in objects if name in o.description.lower())
        robot.grasp(obj)
        robot.place_on(basket)
