def program(robot):
    fridge_words = ["cream cheese", "butter", "milk", "juice", "yogurt", "cheese",
                    "egg", "ketchup", "salad dressing", "pudding", "chocolate pudding",
                    "meat", "fish", "lettuce", "carrot", "tomato", "fruit", "apple",
                    "orange", "drink", "soda"]
    non_fridge = ["can", "basket", "bowl", "plate", "mug", "cereal", "bread", "pasta",
                  "rice", "cookie", "chips", "cracker", "sauce can", "bbq sauce"]

    def is_fridge(o):
        d = (o.description + " " + o.category).lower()
        if o.category in ("basket", "can", "bowl", "plate", "mug"):
            return False
        if "sauce can" in d or "soup" in d:
            return False
        return any(w in d for w in fridge_words)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o is not basket and is_fridge(o)]
    gx, gy, _ = robot.gripper_pos()
    targets.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
