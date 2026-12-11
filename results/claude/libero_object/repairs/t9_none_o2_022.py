def program(robot):
    def find(desc, near):
        c = [o for o in robot.objects() if o.description == desc]
        return min(c, key=lambda o: math.dist(o.pos, near)) if c else None

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2
                and o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.02)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]
    for t in targets:
        desc, last = t.description, t.pos
        for _ in range(4):
            o = find(desc, last)
            b = next((x for x in robot.objects() if x.category == "basket"), basket)
            if o is None:
                break
            last = o.pos
            if in_basket(o, b):
                break
            try:
                robot.grasp(o)
                robot.place_on(b)
            except PrimitiveError:
                continue
