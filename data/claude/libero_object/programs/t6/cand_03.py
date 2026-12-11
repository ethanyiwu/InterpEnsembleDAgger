def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt", "yoghurt",
                "bread", "toast", "egg", "jam", "coffee", "tea", "oatmeal", "oats",
                "granola", "pancake", "syrup", "bacon", "muffin", "bagel", "waffle",
                "croissant", "honey"]

    def is_breakfast(o):
        d = o.description.lower()
        words = d.replace("-", " ").split()
        for k in keywords:
            if (" " in k and k in d) or k in words or (k + "s") in words:
                return True
        return False

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o.category != "basket" and is_breakfast(o)]
    items.sort(key=lambda o: -o.size[2])
    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
