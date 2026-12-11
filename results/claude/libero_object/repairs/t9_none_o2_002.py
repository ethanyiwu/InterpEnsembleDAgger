def program(robot):
    def refresh(o):
        cands = [p for p in robot.objects() if p.description == o.description]
        return min(cands, key=lambda p: math.dist(p.pos, o.pos)) if cands else o

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] < b.pos[2] + b.size[2])

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in ("tomato", "ketchup"))]
    for o in targets:
        for attempt in range(4):
            basket = refresh(basket)
            o = refresh(o)
            if in_basket(o, basket):
                break
            try:
                robot.grasp(o)
                if attempt % 2 == 0:
                    robot.place_on(basket)
                else:
                    robot.place_at(basket.pos[0], basket.pos[1])
            except PrimitiveError:
                continue
