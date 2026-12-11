def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def basket():
        return next(o for o in robot.objects() if o.category == "basket")

    def in_basket(desc):
        o, b = find(desc), basket()
        if o is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2
                and o.pos[2] > b.pos[2] - b.size[2] / 2)

    objs = robot.objects()
    items = [o for o in objs if o.category != "basket"
             and any(k in o.description.lower() for k in keywords)]
    # larger/taller items first so flat items don't get covered or block placement
    items.sort(key=lambda o: -o.size[2])
    for it in items:
        desc = it.description
        for _ in range(4):
            if in_basket(desc):
                break
            o = find(desc)
            if o is None:
                break
            try:
                robot.grasp(o)
                robot.place_on(basket())
            except PrimitiveError:
                continue
