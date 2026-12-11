def program(robot):
    keys = ("tomato", "ketchup", "marinara")

    def basket():
        return next(o for o in robot.objects() if o.category == "basket")

    def find(desc, near):
        cands = [o for o in robot.objects() if o.description == desc]
        return min(cands, key=lambda o: math.dist(o.pos[:2], near[:2])) if cands else None

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    b = basket()
    targets = [(o.description, o.pos) for o in robot.objects()
               if o.category != "basket" and any(k in o.description.lower() for k in keys)]
    for desc, pos in targets:
        for _ in range(5):
            o, b = find(desc, pos), basket()
            if o is None:
                break
            pos = o.pos
            if inside(o, b):
                break
            try:
                robot.grasp(o)
                robot.place_on(b)
            except PrimitiveError:
                continue
