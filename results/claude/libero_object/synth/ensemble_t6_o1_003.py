def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o.category != "basket"
             and any(k in o.description.lower() for k in keywords)]
    # tall items first so flat boxes don't block them in the basket
    items.sort(key=lambda o: -o.size[2])
    for item in items:
        for _ in range(3):
            try:
                robot.grasp(item)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
