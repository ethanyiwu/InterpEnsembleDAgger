def program(robot):
    keywords = ["tomato", "ketchup", "alphabet soup", "bbq", "barbecue", "barbeque",
                "marinara", "salsa", "pizza sauce", "pasta sauce", "spaghetti sauce",
                "passata", "gazpacho"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    for o in objs:
        if o is basket:
            continue
        d = o.description.lower()
        if any(k in d for k in keywords):
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(basket)
                    break
                except Exception:
                    pass
