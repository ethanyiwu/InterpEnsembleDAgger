def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    def is_breakfast(obj):
        words = "".join(c if c.isalnum() else " " for c in obj.description.lower())
        description = " " + " ".join(words.split()) + " "
        return any(f" {item} " in description for item in breakfast)

    for priority in (lambda o: o.size[0] * o.size[1], lambda o: o.size[2]):
        objects = robot.objects()
        basket = next((o for o in objects if o.category == "basket"), None)
        if basket is None:
            return

        items = [o for o in objects if o.category != "basket" and is_breakfast(o)]
        if all(all(abs(o.pos[i] - basket.pos[i]) < basket.size[i] / 2
                   for i in range(3)) for o in items):
            return

        for obj in sorted(items, key=priority, reverse=True):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
