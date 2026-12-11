def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("carton", "dairy", "juice", "milk", "cream cheese", "butter", "yogurt")
    for o in objs:
        if o is basket:
            continue
        text = (o.category + " " + o.description).lower()
        if o.category in ("carton", "dairy") or any(k in text for k in keys):
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except Exception:
                pass
