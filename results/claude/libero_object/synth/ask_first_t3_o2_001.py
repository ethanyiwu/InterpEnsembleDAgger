def program(robot):
    keywords = ["milk", "cream cheese", "cheese", "butter", "yogurt", "dairy", "cream"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o is not basket and
               (o.category in ("cream_cheese", "milk", "butter", "yogurt") or
                any(k in o.description.lower() for k in keywords))]
    for o in targets:
        try:
            robot.grasp(o)
            robot.place_on(basket)
        except Exception:
            pass
