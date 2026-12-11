def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    for o in objs:
        if o.category == "can":
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                pass
