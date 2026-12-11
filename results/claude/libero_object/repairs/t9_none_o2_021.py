def program(robot):
    def fresh(o):
        same = [p for p in robot.objects() if p.description == o.description]
        return min(same, key=lambda p: math.dist(p.pos, o.pos)) if same else o

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup")
    targets = [o for o in objs
               if o.category != "basket" and any(k in o.description.lower() for k in keys)]
    for o in targets:
        for _ in range(5):
            o = fresh(o)
            basket = fresh(basket)
            if in_basket(o, basket):
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
