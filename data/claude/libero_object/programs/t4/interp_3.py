def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    for o in objs:
        if o is basket:
            continue
        d = o.description.lower()
        if o.category == "can" and "tomato" not in d and "sauce" not in d:
            continue
        if any(k in d for k in ("cream cheese", "butter", "milk", "juice", "yogurt", "cheese", "tomato sauce")) or o.category in ("cream_cheese", "carton"):
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except Exception:
                pass
