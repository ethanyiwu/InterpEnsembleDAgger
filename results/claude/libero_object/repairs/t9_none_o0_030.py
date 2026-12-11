def program(robot):
    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def basket_now():
        return next(o for o in robot.objects() if o.category == "basket")

    def in_basket(desc):
        o, b = find(desc), basket_now()
        if o is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 + 0.01 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2 + 0.01 and
                o.pos[2] > b.pos[2] - b.size[2] / 2 - 0.005)

    keys = ("tomato", "ketchup")
    targets = [o for o in robot.objects()
               if o.category != "basket" and any(k in o.description.lower() for k in keys)]
    targets.sort(key=lambda o: o.size[2])
    for t in targets:
        for _ in range(4):
            if in_basket(t.description):
                break
            o = find(t.description)
            if o is None:
                break
            try:
                robot.grasp(o)
                robot.place_on(basket_now())
            except PrimitiveError:
                continue
