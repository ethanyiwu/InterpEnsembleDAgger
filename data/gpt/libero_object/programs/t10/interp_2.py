def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    preserves = ("canning", "canned", "preserve", "jam", "jelly", "marmalade",
                 "pickle", "relish", "chutney", "salsa", "sauce", "compote",
                 "peach", "pear", "cherry", "tomato", "bean", "corn", "pea")
    for obj in objects:
        category = obj.category.lower()
        description = obj.description.lower()
        is_jar = "jar" in category or "jar" in description
        if category == "can" or (
            is_jar and any(word in description for word in preserves)
        ):
            robot.grasp(obj)
            robot.place_on(basket)
