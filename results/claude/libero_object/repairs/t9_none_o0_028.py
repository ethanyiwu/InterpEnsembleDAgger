def program(robot):
    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2 - 0.01)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]
    targets.sort(key=lambda o: o.size[2])
    for _ in range(3):
        pending = []
        for t in targets:
            cur, b = find(t.description), find(basket.description) or basket
            if cur is not None and not in_basket(cur, b):
                pending.append(cur)
        if not pending:
            break
        for o in pending:
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(find(basket.description) or basket)
                except PrimitiveError:
                    o = find(o.description) or o
                    continue
                cur = find(o.description)
                b = find(basket.description) or basket
                if cur is None or in_basket(cur, b):
                    break
                o = cur
