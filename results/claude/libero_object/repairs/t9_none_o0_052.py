def program(robot):
    keys = ("tomato", "ketchup", "marinara")

    def scene():
        objs = robot.objects()
        return objs, next(o for o in objs if o.category == "basket")

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2)

    objs, basket = scene()
    targets = sorted((o for o in objs if o is not basket and
                      any(k in o.description.lower() for k in keys)),
                     key=lambda o: o.size[2])
    for t in targets:
        desc = t.description
        for _ in range(4):
            objs, basket = scene()
            cands = [o for o in objs if o.description == desc]
            if not cands:
                break
            o = min(cands, key=lambda c: math.dist(c.pos, t.pos))
            if inside(o, basket):
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
