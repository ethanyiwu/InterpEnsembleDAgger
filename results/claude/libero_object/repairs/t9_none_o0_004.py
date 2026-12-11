def program(robot):
    def find(o):
        return next((p for p in robot.objects() if p.description == o.description), o)

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.05)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in ("tomato", "ketchup"))]
    targets.sort(key=lambda o: o.size[2])
    for _ in range(4):
        pending = [o for o in targets if not inside(find(o), find(basket))]
        if not pending:
            break
        for o in pending:
            for _ in range(3):
                try:
                    robot.grasp(find(o))
                    robot.place_on(find(basket))
                except PrimitiveError:
                    continue
                if inside(find(o), find(basket)):
                    break
