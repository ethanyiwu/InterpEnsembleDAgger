def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def current(desc):
        return next(o for o in robot.objects() if o.description == desc)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    # Put tall items in first so flat items rest on top instead of under them.
    items.sort(key=lambda o: -o.size[2])
    descs = [o.description for o in items]

    for _ in range(3):
        pending = [d for d in descs if not in_basket(current(d), basket)]
        if not pending:
            break
        for d in pending:
            for _ in range(3):
                try:
                    robot.grasp(current(d))
                    robot.place_on(basket)
                except PrimitiveError:
                    continue
                if in_basket(current(d), basket):
                    break
