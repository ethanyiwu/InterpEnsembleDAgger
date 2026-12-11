def program(robot):
    keys = ("tomato", "ketchup")

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    def pending():
        objs = robot.objects()
        b = next(o for o in objs if o.category == "basket")
        ts = [o for o in objs
              if o is not b and o.category != "basket"
              and any(k in o.description.lower() for k in keys)
              and not inside(o, b)]
        return b, sorted(ts, key=lambda o: o.size[2])

    for _ in range(5):
        b, ts = pending()
        if not ts:
            break
        for o in ts:
            try:
                robot.grasp(o)
                robot.place_on(b)
            except PrimitiveError:
                continue
