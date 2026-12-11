def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def basket():
        return next(o for o in robot.objects() if o.category == "basket")

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2)

    b = basket()
    items = [o for o in robot.objects() if o.category != "basket"
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    items.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    names = [o.description for o in items]

    for _ in range(3):
        done = True
        for d in names:
            for _ in range(4):
                b, o = basket(), find(d)
                if o is None or inside(o, b):
                    break
                done = False
                try:
                    robot.grasp(o)
                    robot.place_on(basket())
                except PrimitiveError:
                    continue
        if done:
            break
