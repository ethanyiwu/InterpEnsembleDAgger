def program(robot):
    keys = ("tomato", "ketchup")

    def basket_of():
        return next(o for o in robot.objects() if o.category == "basket")

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    def refresh(o):
        same = [p for p in robot.objects() if p.description == o.description]
        return min(same, key=lambda p: math.dist(p.pos, o.pos)) if same else o

    basket = basket_of()
    targets = [o for o in robot.objects()
               if o.category != "basket" and any(k in o.description.lower() for k in keys)]
    for o in targets:
        for _ in range(4):
            o = refresh(o)
            basket = basket_of()
            if inside(o, basket):
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
