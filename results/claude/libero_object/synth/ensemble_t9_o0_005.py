def program(robot):
    def basket():
        return next(o for o in robot.objects() if o.category == "basket")

    keys = ("tomato", "ketchup")
    targets = sorted(
        (o for o in robot.objects()
         if o.category != "basket" and any(k in o.description.lower() for k in keys)),
        key=lambda o: (o.size[2], o.description))

    for t in targets:
        for _ in range(2):
            try:
                o = next(x for x in robot.objects() if x.description == t.description)
                robot.grasp(o)
                robot.place_on(basket())
                break
            except PrimitiveError:
                continue
