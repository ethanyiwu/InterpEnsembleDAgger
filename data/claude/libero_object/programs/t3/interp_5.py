def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("milk", "cream cheese", "butter", "yogurt", "cheese", "cream")
    dairy = [o for o in objs if o is not basket and
             any(k in o.description.lower() or k in o.category.lower().replace("_", " ") for k in keys)]
    if not dairy:
        return
    bx, by = basket.pos[0], basket.pos[1]
    target = min(dairy, key=lambda o: math.hypot(o.pos[0] - bx, o.pos[1] - by))
    robot.grasp(target)
    robot.place_on(basket)
