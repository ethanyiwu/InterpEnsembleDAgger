def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    # Place tall items first so they stand upright on the basket floor,
    # then drop flat items on top/around them.
    items.sort(key=lambda o: -o.size[2])

    def in_basket(desc):
        cur = robot.objects()
        b = next(o for o in cur if o.category == "basket")
        o = next((o for o in cur if o.description == desc), None)
        if o is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2)

    for o in items:
        for _ in range(3):
            try:
                target = next((x for x in robot.objects() if x.description == o.description), o)
                robot.grasp(target)
                b = next(x for x in robot.objects() if x.category == "basket")
                robot.place_on(b)
            except PrimitiveError:
                continue
            if in_basket(o.description):
                break
