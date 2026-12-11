def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    foods = (
        "breakfast", "cereal", "oatmeal", "oats", "porridge", "granola",
        "muesli", "milk", "juice", "coffee", "tea", "bread", "toast",
        "bagel", "muffin", "croissant", "pancake", "waffle", "egg",
        "eggs", "bacon", "sausage", "sausages", "yogurt", "yoghurt",
        "jam", "jelly", "marmalade", "butter", "honey", "maple syrup",
        "banana", "apple", "orange", "grapefruit", "strawberry",
        "blueberry", "raspberry", "berries"
    )
    for obj in objects:
        description = " " + obj.description.lower().replace("-", " ") + " "
        if obj.category == "basket":
            continue
        if any(" " + food + " " in description for food in foods):
            for attempt in range(3):
                try:
                    robot.grasp(obj)
                except PrimitiveError:
                    continue
                robot.place_on(basket)
                break
