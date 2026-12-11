def program(robot):
    b = next(o for o in robot.objects() if o.category == "basket")
    keys = ("tomato", "alphabet soup", "ketchup", "bbq")
    targets = [o for o in robot.objects()
               if o.category != "basket" and
               any(k in o.description.lower() for k in keys)]
    targets.sort(key=lambda o: o.description)
    for o in targets:
        try:
            robot.grasp(o)
            robot.place_on(b)
        except PrimitiveError:
            continue
