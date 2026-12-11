def program(robot):
    keys = ("tomato", "ketchup", "marinara", "pasta sauce", "salsa")

    def get_basket():
        return next(o for o in robot.objects() if o.category == "basket")

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    descs = [o.description for o in robot.objects()
             if o.category != "basket" and any(k in o.description.lower() for k in keys)]
    for d in descs:
        for i in range(6):
            b = get_basket()
            o = next((x for x in robot.objects()
                      if x.description == d and not inside(x, b)), None)
            if o is None:
                break
            try:
                robot.grasp(o)
                if i % 2 == 0:
                    robot.place_on(b)
                else:
                    robot.place_at(b.pos[0], b.pos[1])
            except PrimitiveError:
                continue
