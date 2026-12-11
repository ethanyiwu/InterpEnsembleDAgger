def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    cans = [o for o in objs if o.category == "can"]
    can = min(cans, key=lambda o: math.dist(o.pos, basket.pos))
    robot.grasp(can)
    robot.place_on(basket)
