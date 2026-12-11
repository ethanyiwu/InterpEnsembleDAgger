def program(robot):
    def refresh(o):
        cands = [p for p in robot.objects() if p.description == o.description]
        return min(cands, key=lambda p: math.dist(p.pos, o.pos)) if cands else o

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup", "marinara")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]
    for o in targets:
        for _ in range(5):
            basket = refresh(basket)
            o = refresh(o)
            if inside(o, basket):
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
