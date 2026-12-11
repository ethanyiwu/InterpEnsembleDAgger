def program(robot):
    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(desc):
        o, b = find(desc), next(o for o in robot.objects() if o.category == "basket")
        if o is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    objs = robot.objects()
    keys = ("tomato", "ketchup")
    targets = [o.description for o in objs
               if o.category != "basket" and any(k in o.description.lower() for k in keys)]
    for desc in targets:
        for _ in range(4):
            if in_basket(desc):
                break
            o = find(desc)
            basket = next(b for b in robot.objects() if b.category == "basket")
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
