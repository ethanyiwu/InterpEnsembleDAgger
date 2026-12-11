def program(robot):
    keys = ("tomato", "ketchup", "bbq", "barbecue", "marinara", "pasta sauce", "salsa")

    def scene():
        objs = robot.objects()
        return objs, next(o for o in objs if o.category == "basket")

    def find(desc):
        objs, b = scene()
        return next(o for o in objs if o.description == desc), b

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    objs, basket = scene()
    descs = [o.description for o in objs
             if o is not basket and any(k in o.description.lower() for k in keys)]
    for d in descs:
        for i in range(4):
            o, b = find(d)
            if inside(o, b):
                break
            try:
                robot.grasp(o)
                if i % 2 == 0:
                    robot.place_on(b)
                else:
                    robot.place_at(b.pos[0], b.pos[1])
            except PrimitiveError:
                continue
