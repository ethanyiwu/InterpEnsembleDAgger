def program(robot):
    keywords = ["tomato", "ketchup", "marinara", "salsa", "pizza sauce",
                "pasta sauce", "spaghetti sauce", "passata", "gazpacho",
                "bbq sauce", "barbecue sauce"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o is not basket
               and any(k in o.description.lower() for k in keywords)]
    targets.sort(key=lambda o: abs(o.pos[1] - basket.pos[1]))
    for o in targets:
        try:
            robot.grasp(o)
            robot.place_on(basket)
        except Exception:
            pass
