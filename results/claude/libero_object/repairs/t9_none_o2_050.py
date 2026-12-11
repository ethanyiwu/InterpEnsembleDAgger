def program(robot):
    keys = ("tomato", "ketchup")

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.05)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o.description for o in objs
               if o.category != "basket" and any(k in o.description.lower() for k in keys)]
    for desc in targets:
        for _ in range(5):
            o = find(desc)
            basket = next(b for b in robot.objects() if b.category == "basket")
            if o is None or in_basket(o, basket):
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
