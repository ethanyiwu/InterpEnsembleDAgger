def program(robot):
    keys = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt", "egg",
            "bread", "toast", "bagel", "jam", "jelly", "syrup", "honey", "coffee",
            "tea", "oat", "granola", "pancake", "waffle", "muffin", "ketchup"]
    exclude = ["bbq", "barbecue", "salad dressing"]
    basket = next(o for o in robot.objects() if o.category == "basket")
    for o in robot.objects():
        d = o.description.lower()
        if o.category == "basket" or any(x in d for x in exclude):
            continue
        if any(k in d for k in keys):
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                pass
