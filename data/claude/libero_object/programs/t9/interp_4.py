def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    tomatoes = [o for o in objs if "tomato" in o.description.lower() and o is not basket]
    if not tomatoes:
        return
    target = min(tomatoes, key=lambda o: math.dist(o.pos, basket.pos))
    robot.grasp(target)
    robot.place_on(basket)
