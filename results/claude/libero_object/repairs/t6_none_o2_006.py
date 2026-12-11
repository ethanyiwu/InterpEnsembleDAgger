def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    # Place tall items first so they stand upright, then flat items on the floor beside them.
    items.sort(key=lambda o: (-round(o.size[2], 2),
                              math.hypot(o.pos[0] - gx, o.pos[1] - gy)))

    def current(o):
        for c in robot.objects():
            if c.description == o.description:
                return c
        return o

    def inside(o):
        b = next((c for c in robot.objects() if c.category == "basket"), basket)
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2 - 0.01)

    for o in items:
        for _ in range(4):
            o = current(o)
            if inside(o):
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
