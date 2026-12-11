def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs
               if "alphabet soup" in o.description.lower()
               or "cream cheese" in o.description.lower()]
    for o in targets:
        try:
            robot.grasp(o)
        except PrimitiveError:
            try:
                robot.grasp(o)
            except PrimitiveError:
                continue
        robot.place_on(basket)
