def program(robot):
    keywords = ["sauce", "ketchup", "sriracha", "salsa"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    for o in objs:
        d = o.description.lower()
        if o.category == "basket" or "soup" in d or "dressing" in d:
            continue
        if any(k in d for k in keywords):
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                pass
