def program(robot):
    keywords = ["tomato", "ketchup", "marinara", "salsa", "pizza sauce",
                "pasta sauce", "spaghetti sauce", "passata", "gazpacho",
                "bbq sauce", "barbecue sauce", "alphabet soup"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = sorted(
        (o for o in objs if o is not basket
         and any(k in o.description.lower() for k in keywords)),
        key=lambda o: o.description.lower())
    for o in targets:
        try:
            robot.grasp(o)
            robot.place_on(basket)
        except Exception:
            pass
