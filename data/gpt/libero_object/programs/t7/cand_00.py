def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    breakfast = (
        "cereal", "milk", "juice", "oatmeal", "oats", "granola",
        "pancake", "waffle", "bread", "toast", "bagel", "croissant",
        "muffin", "egg", "eggs", "bacon", "sausage", "butter",
        "jam", "jelly", "honey", "yogurt", "coffee", "tea",
        "banana", "apple", "orange", "berries"
    )
    for obj in objects:
        words = obj.description.lower().replace("-", " ").split()
        if obj is not basket and any(w in words for w in breakfast):
            for attempt in range(3):
                try:
                    robot.grasp(obj)
                    break
                except PrimitiveError:
                    if attempt == 2:
                        raise
            robot.place_on(basket)
