def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    sauces = [o for o in objs if "sauce" in o.description.lower() and o is not basket]
    if not sauces:
        return
    target = min(sauces, key=lambda o: math.dist(o.pos, basket.pos))
    robot.grasp(target)
    robot.place_on(basket)
