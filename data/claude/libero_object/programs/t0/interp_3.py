def program(robot):
    keywords = ("sauce", "soup", "milk", "juice", "ketchup", "dressing",
                "broth", "oil", "syrup", "vinegar", "mayo", "drink")
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs
               if o is not basket and (o.category in ("can", "carton")
                   or any(k in o.description.lower() for k in keywords))]
    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
                break
            except PrimitiveError:
                continue
        else:
            continue
        robot.place_on(basket)
