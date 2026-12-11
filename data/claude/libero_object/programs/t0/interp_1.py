def program(robot):
    keywords = ["sauce", "ketchup", "bbq", "barbecue", "dressing", "mayo",
                "mustard", "condiment", "relish", "salsa", "vinegar", "soy",
                "hot sauce", "sriracha", "dip"]
    basket = next(o for o in robot.objects() if o.category == "basket")
    for o in robot.objects():
        d = (o.description + " " + o.category).lower()
        if o.category == "basket" or "soup" in d:
            continue
        if any(k in d for k in keywords):
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                pass
