def program(robot):
    keys = ("tomato", "ketchup", "marinara")

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2
                and o.pos[2] > b.pos[2] - b.size[2] / 2 - 0.01)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]
    # place shorter items first so tall ones don't topple onto/out of them
    targets.sort(key=lambda o: o.size[2])
    for t in targets:
        for _ in range(4):
            o = find(t.description)
            basket = next(b for b in robot.objects() if b.category == "basket")
            if o is None or in_basket(o, basket):
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
    # final pass: re-check everything is still in the basket
    for t in targets:
        for _ in range(3):
            o = find(t.description)
            basket = next(b for b in robot.objects() if b.category == "basket")
            if o is None or in_basket(o, basket):
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
