def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    soup = next(o for o in objs if "alphabet soup" in o.description.lower())
    cheese = next(o for o in objs if o.category == "cream_cheese")
    for item in (soup, cheese):
        for _ in range(3):
            try:
                robot.grasp(item)
                break
            except PrimitiveError:
                pass
        robot.place_on(basket)
