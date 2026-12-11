def program(robot):
    keys = ("tomato", "ketchup", "marinara")

    def scene():
        objs = robot.objects()
        basket = next(o for o in objs if o.category == "basket")
        targets = [o for o in objs
                   if o is not basket and any(k in o.description.lower() for k in keys)]
        return basket, targets

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2 and
                o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.05)

    for _ in range(4):
        basket, targets = scene()
        todo = [o for o in targets if not inside(o, basket)]
        if not todo:
            return
        for o in todo:
            basket, targets = scene()
            cur = next((t for t in targets if t.description == o.description), None)
            if cur is None or inside(cur, basket):
                continue
            try:
                robot.grasp(cur)
                robot.place_on(basket)
            except PrimitiveError:
                continue
