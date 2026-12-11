def program(robot):
    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(desc):
        b = next(o for o in robot.objects() if o.category == "basket")
        o = find(desc)
        return (o is not None
                and abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o.description for o in objs
               if o is not basket and any(k in o.description.lower() for k in ("tomato", "ketchup"))]
    for desc in targets:
        for _ in range(5):
            if in_basket(desc):
                break
            try:
                robot.grasp(find(desc))
                robot.place_on(next(o for o in robot.objects() if o.category == "basket"))
            except PrimitiveError:
                continue
