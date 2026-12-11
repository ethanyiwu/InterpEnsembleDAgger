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
        return b, {o.description: o for o in cur}

    def in_basket(name):
        b, cur = current()
        o = cur.get(name)
        if o is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2 - 0.01)

    for _ in range(3):
        todo = [n for n in names if not in_basket(n)]
        if not todo:
            break
        _, cur = current()
        gx, gy, _ = robot.gripper_pos()
        todo.sort(key=lambda n: (-cur[n].size[2],
                                 math.hypot(cur[n].pos[0] - gx, cur[n].pos[1] - gy)))
        for n in todo:
            for _ in range(3):
                try:
                    b, cur = current()
                    robot.grasp(cur[n])
                    robot.place_on(b)
                except PrimitiveError:
                    continue
                if in_basket(n):
                    break
