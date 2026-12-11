def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    can = next(o for o in objects if o.category == "can")
    robot.grasp(can)
    robot.place_on(basket)
