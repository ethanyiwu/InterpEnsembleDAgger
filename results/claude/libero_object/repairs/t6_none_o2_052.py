def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def find(desc=None, cat=None):
        for o in robot.objects():
            if (desc is not None and o.description == desc) or (cat is not None and o.category == cat):
                return o
        return None

    def in_basket(desc):
        o, b = find(desc=desc), find(cat="basket")
        if o is None or b is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2
                and o.pos[2] >= b.pos[2] - b.size[2] / 2 - 0.01)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    items.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    for item in items:
        desc = item.description
        for _ in range(4):
            if in_basket(desc):
                break
            o = find(desc=desc)
            if o is None:
                break
            try:
                robot.grasp(o)
                robot.place_on(find(cat="basket"))
            except PrimitiveError:
                continue
