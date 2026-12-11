def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup", "marinara", "salsa")
    for o in objs:
        if o is basket:
            continue
        text = (o.description + " " + o.category).lower()
        if any(k in text for k in keys):
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except Exception:
                pass
