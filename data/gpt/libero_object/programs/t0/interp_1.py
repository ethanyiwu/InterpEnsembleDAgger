def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    keywords = (
        "sauce", "condiment", "spread", "butter", "cream cheese",
        "ketchup", "mustard", "mayonnaise", "mayo", "relish",
        "salsa", "pesto", "dressing", "jam", "jelly", "marmalade",
        "honey", "syrup", "chutney", "hummus", "tahini",
        "guacamole", "tzatziki", "margarine", "nutella",
    )
    for obj in objects:
        if obj is basket:
            continue
        name = (obj.category + " " + obj.description).lower()
        name = name.replace("_", " ").replace("-", " ")
        if any(keyword in name for keyword in keywords):
            robot.grasp(obj)
            robot.place_on(basket)
