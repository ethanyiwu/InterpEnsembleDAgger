def program(robot):
    def find(desc):
        return next(o for o in robot.objects() if o.description == desc)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.05)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o.description for o in objs
               if o is not basket and any(k in o.description.lower() for k in ("tomato", "ketchup"))]
    targets.sort(key=lambda d: find(d).size[2])
    for _ in range(3):
        pending = [d for d in targets if not in_basket(find(d), find(basket.description))]
        if not pending:
            break
        for d in pending:
            for _ in range(3):
                try:
                    robot.grasp(find(d))
                    robot.place_on(find(basket.description))
                except PrimitiveError:
                    continue
                if in_basket(find(d), find(basket.description)):
                    break
