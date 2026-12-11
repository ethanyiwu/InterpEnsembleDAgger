def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    packages = {"can", "tin", "jar", "bottle", "box", "carton",
                "packet", "pouch", "tube", "container"}
    for obj in objects:
        description = obj.description.lower()
        tomato_based = any(word in description for word in
                           ("tomato", "ketchup", "catsup", "marinara", "passata"))
        packaged = (obj.category.lower() in packages or
                    any(word in description.split() for word in packages))
        if tomato_based and packaged:
            robot.grasp(obj)
            robot.place_on(basket)
