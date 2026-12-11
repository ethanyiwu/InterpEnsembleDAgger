def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    for o in objs:
        d = o.description.lower()
        if o.category == "carton" or "milk" in d or "juice" in d:
            if o is basket:
                continue
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except Exception:
                pass
