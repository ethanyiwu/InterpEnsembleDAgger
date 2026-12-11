def program(robot):
    def basket():
        return next(o for o in robot.objects() if o.category == "basket")

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    keys = ("tomato", "ketchup")
    names = [o.description for o in sorted(
        (o for o in robot.objects()
         if o.category != "basket" and any(k in o.description.lower() for k in keys)),
        key=lambda o: o.size[2])]

    for _ in range(3):
        b = basket()
        pending = [o for o in robot.objects()
                   if o.description in names and not inside(o, b)]
        if not pending:
            break
        pending.sort(key=lambda o: o.size[2])
        for o in pending:
            try:
                robot.grasp(o)
                robot.place_on(basket())
            except PrimitiveError:
                continue
