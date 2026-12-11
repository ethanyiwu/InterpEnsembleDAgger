def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup", "bbq", "barbecue", "alphabet soup", "marinara", "pasta sauce", "salsa")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]
    targets.sort(key=lambda o: -o.pos[0])
    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
