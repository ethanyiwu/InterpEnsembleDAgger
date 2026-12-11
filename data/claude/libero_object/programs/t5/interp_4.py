def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("milk", "juice", "butter", "cheese", "yogurt", "cream", "egg")
    items = [o for o in objs if o is not basket and
             any(k in (o.description + " " + o.category).lower() for k in keys)]
    if not items:
        return
    bx, by = basket.pos[0], basket.pos[1]
    target = min(items, key=lambda o: math.hypot(o.pos[0] - bx, o.pos[1] - by))
    robot.grasp(target)
    robot.place_on(basket)
