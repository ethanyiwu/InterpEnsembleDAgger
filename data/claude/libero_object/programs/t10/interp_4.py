def program(robot):
    non_food = ("soda", "cola", "spray", "paint", "beer", "seltzer", "aerosol", "sparkling", "energy drink")
    food = ("soup", "sauce", "bean", "tomato", "corn", "tuna", "pea", "fruit", "chili", "meat",
            "spam", "food", "vegetable", "pasta", "chicken", "fish", "salmon", "olive", "pineapple",
            "peach", "mushroom", "carrot", "broth", "stew", "milk", "coconut", "pumpkin", "cranberry")
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    for o in objs:
        if o.category != "can":
            continue
        d = o.description.lower()
        if any(w in d for w in non_food) or not any(w in d for w in food):
            continue
        try:
            robot.grasp(o)
        except PrimitiveError:
            try:
                robot.grasp(o)
            except PrimitiveError:
                continue
        robot.place_on(basket)
