def program(robot):
    keys = ("tomato", "ketchup", "marinara")

    def scene():
        objs = robot.objects()
        return objs, next(o for o in objs if o.category == "basket")

    def inside(o, b):
        return all(abs(o.pos[i] - b.pos[i]) < b.size[i] / 2 for i in (0, 1))

    objs, basket = scene()
    targets = [(o.description, o.pos) for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]
    for desc, pos in targets:
        for _ in range(4):
            objs, basket = scene()
            cands = [o for o in objs if o.description == desc]
            if not cands:
                break
            o = min(cands, key=lambda c: math.dist(c.pos, pos))
            if inside(o, basket):
                break
            pos = o.pos
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                pass
