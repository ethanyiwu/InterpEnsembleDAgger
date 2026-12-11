def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket" or "basket" in o.description.lower())
    keys = ("sauce", "ketchup", "dressing", "mayo", "mustard")
    sauces = [o for o in objs if o is not basket and any(k in o.description.lower() for k in keys)]
    for s in sauces:
        for _ in range(3):
            try:
                robot.grasp(s)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
