def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category.lower() == "basket")
    foods = (
        "food", "fruit", "vegetable", "bread", "cereal", "oat", "egg",
        "milk", "juice", "coffee", "tea", "yogurt", "cheese", "butter",
        "jam", "jelly", "honey", "syrup", "sugar", "flour", "rice",
        "pasta", "noodle", "soup", "bean", "meat", "fish", "tuna",
        "sausage", "bacon", "ham", "chicken", "pudding", "gelatin",
        "chocolate", "cracker", "cookie", "nut", "apple", "banana",
        "orange", "pear", "peach", "berry", "grape", "tomato",
        "potato", "carrot", "sauce", "ketchup", "mustard", "dressing",
        "mayonnaise", "oil", "vinegar", "salt", "pepper", "water"
    )
    nonfoods = ("soap", "detergent", "cleaner", "bleach", "shampoo",
                "lotion", "empty", "toy", "plastic fruit", "fake")
    packages = {"bottle", "can", "carton", "box", "bag", "jar"}
    for obj in objects:
        if obj is basket:
            continue
        label = (obj.category + " " + obj.description).lower()
        if any(word in label for word in nonfoods):
            continue
        if obj.category.lower() in packages or any(word in label for word in foods):
            for _ in range(3):
                try:
                    robot.grasp(obj)
                    break
                except PrimitiveError:
                    pass
            else:
                continue
            robot.place_on(basket)
