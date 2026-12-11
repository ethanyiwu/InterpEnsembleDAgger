def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    names = [o.description for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o):
        b = next(x for x in robot.objects() if x.category == "basket")
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    # Put taller items in first so small items don't end up underneath them.
    names.sort(key=lambda d: -find(d).size[2])
    for _ in range(2):
        for d in names:
            for _ in range(3):
                o = find(d)
                if o is None or in_basket(o):
                    break
                try:
                    robot.grasp(o)
                    b = next(x for x in robot.objects() if x.category == "basket")
                    robot.place_on(b)
                except PrimitiveError:
                    continue
