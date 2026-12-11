def program(robot):
    keys = ("tomato", "ketchup", "bbq", "barbecue", "marinara", "pasta sauce", "salsa")

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    descs = [o.description for o in objs
             if o is not basket and any(k in o.description.lower() for k in keys)]
    for d in descs:
        for _ in range(4):
            o, b = find(d), next(x for x in robot.objects() if x.category == "basket")
            if o is None or in_basket(o, b):
                break
            try:
                robot.grasp(o)
                gp, op = robot.gripper_pos(), find(d).pos
                if math.dist(gp, op) > 0.1:
                    continue
                robot.place_on(b)
            except PrimitiveError:
                continue
