def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category.lower() == "basket")
    categories = {
        "bowl", "plate", "dish", "mug", "cup", "glass", "saucer",
        "spoon", "fork", "knife", "utensil", "cutlery", "pitcher",
        "jug", "teapot", "creamer", "tray", "napkin", "placemat"
    }
    breakfast = {
        "breakfast", "cereal", "oatmeal", "oats", "porridge", "granola",
        "bread", "toast", "bagel", "croissant", "muffin", "pancake",
        "pancakes", "waffle", "waffles", "eggs", "egg", "bacon",
        "sausage", "sausages", "yogurt", "yoghurt", "milk", "juice",
        "coffee", "tea", "cocoa", "butter", "jam", "jelly", "marmalade",
        "honey", "syrup", "sugar", "fruit", "apple", "banana", "orange",
        "grapefruit", "berries", "strawberries", "blueberries"
    }
    for obj in objects:
        if obj is basket or obj.category.lower() == "basket":
            continue
        words = set(obj.description.lower().replace("-", " ").split())
        if obj.category.lower() in categories or words & breakfast:
            for attempt in range(3):
                try:
                    robot.grasp(obj)
                except PrimitiveError:
                    continue
                robot.place_on(basket)
                break
