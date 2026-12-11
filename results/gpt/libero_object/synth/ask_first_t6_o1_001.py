def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    foods = (
        "cereal", "oatmeal", "porridge", "granola", "muesli",
        "egg", "eggs", "bacon", "breakfast sausage", "bread", "toast",
        "bagel", "muffin", "croissant", "pancake", "waffle", "yogurt",
        "yoghurt", "milk", "coffee", "tea", "juice", "banana", "berries",
        "strawberry", "blueberry", "grapefruit", "butter", "cream cheese",
        "jam", "marmalade", "honey", "maple syrup",
    )
    for obj in sorted(objects, key=lambda o: o.size[2]):
        words = "".join(c if c.isalnum() else " " for c in obj.description.lower())
        name = " " + " ".join(words.split()) + " "
        if obj is basket or not (
            obj.category == "cream_cheese" or any(f" {food} " in name for food in foods)
        ):
            continue
        for _ in range(3):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
