def program(robot):
    dairy = ("cream cheese", "butter", "milk", "yogurt", "cheese")
    basket = next(o for o in robot.objects() if o.category == "basket")
    for o in robot.objects():
        if o is basket:
            continue
        text = (o.description + " " + o.category).lower().replace("_", " ")
        if any(k in text for k in dairy):
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                pass
