def program(robot):
    def find_basket(objs):
        return next(o for o in objs if o.category == "basket")

    def targets(objs, basket):
        return [o for o in objs
                if o is not basket and any(k in o.description.lower() for k in ("tomato", "ketchup"))]

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2
                and o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.02)

    for _ in range(4):
        objs = robot.objects()
        basket = find_basket(objs)
        todo = [o for o in targets(objs, basket) if not in_basket(o, basket)]
        if not todo:
            break
        todo.sort(key=lambda o: o.size[2])
        for o in todo:
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(basket)
                except PrimitiveError:
                    continue
                cur = robot.objects()
                b = find_basket(cur)
                m = next((c for c in cur if c.description == o.description), None)
                if m is not None and in_basket(m, b):
                    break
                if m is not None:
                    o = m
