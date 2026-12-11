def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keywords = ("juice", "milk", "coffee", "tea")
    drinks = [o for o in objs if o.category != "basket" and
              (any(k in o.description.lower() for k in keywords))]
    for d in drinks:
        try:
            robot.grasp(d)
            robot.place_on(basket)
        except Exception:
            pass
