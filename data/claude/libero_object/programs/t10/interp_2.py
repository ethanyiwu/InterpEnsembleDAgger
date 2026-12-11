def program(robot):
    objs = robot.objects()
    cans = [o for o in objs if o.category == "can"]
    basket = next(o for o in objs if o.category == "basket")
    can = min(cans, key=lambda o: math.hypot(o.pos[0], o.pos[1]))
    robot.grasp(can)
    robot.place_on(basket)
