def program(robot):
    keywords = ["milk", "cream", "cheese", "butter", "yogurt", "pudding"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o is not basket and
               any(k in o.description.lower() for k in keywords)]
    bx, by = basket.pos[0], basket.pos[1]
    targets.sort(key=lambda o: math.hypot(o.pos[0] - bx, o.pos[1] - by))
    for o in targets:
        try:
            robot.grasp(o)
            robot.place_on(basket)
        except Exception:
            pass
