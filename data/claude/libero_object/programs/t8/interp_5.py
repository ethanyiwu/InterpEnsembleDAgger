def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o.category == "can" and "tomato" in o.description.lower()]
    for o in targets:
        try:
            robot.grasp(o)
        except PrimitiveError:
            continue
        robot.place_on(basket)
