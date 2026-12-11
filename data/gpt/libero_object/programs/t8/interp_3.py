def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    packaging = ("can", "jar", "bottle", "box", "carton", "packet", "pouch", "bag", "tin")
    for obj in objects:
        desc = obj.description.lower()
        packaged = obj.category.lower() in packaging or any(
            word in desc.split() for word in packaging
        )
        if packaged and any(word in desc for word in (
            "tomato", "ketchup", "catsup", "marinara"
        )):
            robot.grasp(obj)
            robot.place_on(basket)
