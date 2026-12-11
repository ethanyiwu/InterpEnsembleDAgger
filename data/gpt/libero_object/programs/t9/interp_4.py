def program(robot):
    objects = robot.objects()
    baskets = [o for o in objects if o.category == "basket"]
    if not baskets:
        return
    basket = baskets[0]
    packaging = ("can", "tin", "jar", "bottle", "box", "carton", "pouch", "packet", "tub")
    for obj in objects:
        description = obj.description.lower()
        tomato_based = any(
            word in description for word in ("tomato", "ketchup", "marinara")
        )
        packaged = (
            obj.category.lower() in packaging
            or any(word in description.split() for word in packaging)
        )
        if tomato_based and packaged:
            robot.grasp(obj)
            robot.place_on(basket)
