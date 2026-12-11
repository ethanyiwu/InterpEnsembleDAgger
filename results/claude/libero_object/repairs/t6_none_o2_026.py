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

    def in_basket(desc):
        o, b = find(desc), find(basket.description) or basket
        if o is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 + 0.02 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2 + 0.02 and
                o.pos[2] > b.pos[2] - b.size[2] / 2 - 0.01)

    # Place taller items first so short ones don't end up underneath and tip them out
    names.sort(key=lambda d: -find(d).size[2])
    for d in names:
        for _ in range(4):
            if in_basket(d):
                break
            try:
                robot.grasp(find(d))
                robot.place_on(find(basket.description) or basket)
            except PrimitiveError:
                continue
