def program(robot):
    def fresh(o):
        c = [p for p in robot.objects() if p.description == o.description]
        return min(c, key=lambda p: math.dist(p.pos, o.pos)) if c else o

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.02)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in ("tomato", "ketchup"))]
    targets.sort(key=lambda o: o.size[2])
    for o in targets:
        for _ in range(4):
            o = fresh(o)
            basket = fresh(basket)
            if inside(o, basket):
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
