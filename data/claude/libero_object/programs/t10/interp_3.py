def program(robot):
    objs = robot.objects()
    baskets = [o for o in objs if o.category == "basket"]
    if not baskets:
        return
    basket = baskets[0]
    non_food = {"basket", "bowl", "plate", "mug", "cup", "tray", "pan", "pot", "caddy", "rack"}
    food_words = ("can", "carton", "bottle", "box", "cheese", "jar", "soup", "sauce",
                  "milk", "juice", "butter", "dressing", "ketchup", "food", "pudding")
    items = [o for o in objs
             if o.category not in non_food
             and (o.category in ("can", "carton", "bottle", "box", "cream_cheese", "jar")
                  or any(w in o.description.lower() for w in food_words))]
    gx, gy, _ = robot.gripper_pos()
    items.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    for o in items:
        for _ in range(2):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
