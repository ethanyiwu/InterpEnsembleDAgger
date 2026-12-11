def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    for name in ("alphabet soup", "tomato sauce"):
        obj = next(obj for obj in objects if name in obj.description.lower())
        robot.grasp(obj)
        robot.place_on(basket)
