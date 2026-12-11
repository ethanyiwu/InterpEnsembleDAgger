def program(robot):
    keywords = ["milk", "cream", "cheese", "butter", "yogurt", "dairy",
                "dressing", "ranch", "chocolate pudding", "pudding"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o is not basket and
               any(k in o.description.lower() for k in keywords)]
    for o in targets:
        try:
            robot.grasp(o)
            robot.place_on(basket)
        except Exception:
            pass
