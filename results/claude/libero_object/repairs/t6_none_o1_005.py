def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def lookup(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(desc):
        o = lookup(desc)
        b = next(x for x in robot.objects() if x.category == "basket")
        if o is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    # Place larger/taller items first so flat items don't get covered or knocked out
    items.sort(key=lambda o: -o.size[2])
    for o in items:
        desc = o.description
        for _ in range(4):
            if in_basket(desc):
                break
            cur = lookup(desc)
            if cur is None:
                break
            try:
                robot.grasp(cur)
                b = next(x for x in robot.objects() if x.category == "basket")
                robot.place_on(b)
            except PrimitiveError:
                continue
