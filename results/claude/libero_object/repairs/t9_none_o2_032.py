def program(robot):
    def basket():
        return next(o for o in robot.objects() if o.category == "basket")

    def refresh(o):
        cands = [p for p in robot.objects() if p.description == o.description]
        if not cands:
            return o
        return min(cands, key=lambda p: math.dist(p.pos, o.pos))

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2
                and o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.03)

    keys = ("tomato", "ketchup")
    b0 = basket()
    targets = [o for o in robot.objects()
               if o.category != "basket" and any(k in o.description.lower() for k in keys)]
    targets.sort(key=lambda o: o.size[2])
    for o in targets:
        for _ in range(4):
            o = refresh(o)
            b = basket()
            if inside(o, b):
                break
            try:
                robot.grasp(o)
                robot.place_on(b)
            except PrimitiveError:
                continue
            if inside(refresh(o), basket()):
                break
