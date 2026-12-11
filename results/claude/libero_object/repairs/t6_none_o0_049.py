def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    names = [o.description for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]

    def current():
        cur = robot.objects()
        b = next(o for o in cur if o.category == "basket")
        return b, {o.description: o for o in cur if o is not b}

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2 - 0.01)

    for _ in range(4):
        b, cur = current()
        todo = [cur[n] for n in names if n in cur and not inside(cur[n], b)]
        if not todo:
            break
        gx, gy, _ = robot.gripper_pos()
        # Tall items first, flat items last, so nothing lands on a flat item.
        todo.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
        for o in todo:
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(b)
                    break
                except PrimitiveError:
                    continue
