def program(robot):
    keywords = ["milk", "cream cheese", "butter", "cheese", "yogurt", "cream"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    for o in objs:
        if o is basket:
            continue
        text = (o.description + " " + o.category).lower().replace("_", " ")
        if "dressing" in text:
            continue
        if any(k in text for k in keywords):
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except Exception:
                pass
