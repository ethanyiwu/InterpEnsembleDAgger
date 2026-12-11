def program(robot):
    objs = robot.objects()
    can = next(o for o in objs if o.category == "can")
    basket = next(o for o in objs if o.category == "basket")
    robot.grasp(can)
    robot.place_on(basket)
