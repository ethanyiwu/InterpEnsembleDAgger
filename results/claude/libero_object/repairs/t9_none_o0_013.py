def program(robot):
    def find(desc, near):
        cands = [o for o in robot.objects() if o.description == desc]
        return min(cands, key=lambda o: math.dist(o.pos[:2], near[:2])) if cands else None

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in ("tomato", "ketchup"))]
    for t in targets:
        o = t
        for _ in range(4):
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                pass
            basket = next(b for b in robot.objects() if b.category == "basket")
            o = find(t.description, o.pos) or o
            if in_basket(o, basket):
                break
