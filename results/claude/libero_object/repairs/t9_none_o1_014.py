def program(robot):
    keys = ("tomato", "ketchup", "marinara", "pasta sauce")

    def scene():
        objs = robot.objects()
        return objs, next(o for o in objs if o.category == "basket")

    def find(desc):
        objs, basket = scene()
        return next(o for o in objs if o.description == desc), basket

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] < b.pos[2] + b.size[2] / 2)

    objs, basket = scene()
    targets = [o.description for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]
    # shorter items first so taller ones don't block later placements
    targets.sort(key=lambda d: next(o for o in objs if o.description == d).size[2])

    for _ in range(3):
        for d in targets:
            for _ in range(3):
                o, basket = find(d)
                if inside(o, basket):
                    break
                try:
                    robot.grasp(o)
                    robot.place_on(basket)
                except PrimitiveError:
                    continue
        if all(inside(*find(d)) for d in targets):
            break
