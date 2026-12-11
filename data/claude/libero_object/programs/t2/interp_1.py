def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    liquid_kw = ("milk", "yogurt drink", "kefir", "buttermilk", "chocolate milk")
    for o in objs:
        d = o.description.lower()
        if o is basket or "cheese" in d or "butter" in d.replace("buttermilk", ""):
            continue
        if any(k in d for k in liquid_kw):
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except Exception:
                pass
