def program(robot):
    dairy_words = ("milk", "cheese", "butter", "yogurt", "yoghurt", "cream", "dairy")
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket" or "basket" in o.description)

    def is_dairy(o):
        text = (o.category + " " + o.description).lower()
        return any(w in text for w in dairy_words) and o is not basket

    for o in sorted((o for o in objs if is_dairy(o)),
                    key=lambda o: math.dist(o.pos[:2], robot.gripper_pos()[:2])):
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
