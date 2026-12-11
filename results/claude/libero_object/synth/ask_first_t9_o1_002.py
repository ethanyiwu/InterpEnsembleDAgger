def program(robot):
    keywords = ["tomato", "ketchup", "alphabet soup", "marinara", "salsa",
                "pizza sauce", "pasta sauce", "spaghetti sauce", "passata", "gazpacho"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    for o in objs:
        if o is basket:
            continue
        d = o.description.lower()
        if any(k in d for k in keywords):
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except Exception:
                pass
