def program(robot):
    breakfast = ["orange juice", "juice", "milk", "cereal", "butter", "cream cheese",
                 "yogurt", "coffee", "tea", "bread", "egg", "oat", "granola", "bagel"]
    exclude = ["ketchup", "bbq", "sauce", "dressing", "mustard", "mayo", "soup",
               "pudding", "dessert", "cake", "cookie", "candy", "tomato"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    for o in objs:
        d = o.description.lower()
        if o is basket or any(e in d for e in exclude) or not any(b in d for b in breakfast):
            continue
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
