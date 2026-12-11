def program(robot):
    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(desc):
        b, o = find("basket") or basket, find(desc)
        if o is None:
            return False
        bx, by, bz = b.pos
        dx, dy, dz = b.size
        x, y, z = o.pos
        return (abs(x - bx) < dx / 2 and abs(y - by) < dy / 2
                and z < bz + dz / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]
    targets.sort(key=lambda o: o.size[2])
    for t in targets:
        for _ in range(4):
            o = find(t.description) or t
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
            if in_basket(t.description):
                break
