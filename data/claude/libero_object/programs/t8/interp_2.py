def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    raw = {"tomato", "tomatoes"}
    targets = [
        o for o in objs
        if o is not basket
        and "tomato" in o.description.lower()
        and o.description.lower().strip() not in raw
        and o.category.lower() not in raw
        and not any(w in o.description.lower() for w in ("whole tomato", "raw tomato", "fresh tomato", "cherry tomato"))
    ]
    for o in targets:
        try:
            robot.grasp(o)
            robot.place_on(basket)
        except Exception:
            pass
