def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o.category == "can" and
               ("alphabet soup" in o.description.lower() or "tomato sauce" in o.description.lower())]
    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
                break
            except Exception:
                pass
        else:
            continue
        robot.place_on(basket)
