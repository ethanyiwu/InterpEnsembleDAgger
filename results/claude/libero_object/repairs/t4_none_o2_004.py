def program(robot):
    fridge_words = ["cream cheese", "butter", "milk", "juice", "yogurt", "cheese",
                    "egg", "ketchup", "salad dressing", "meat", "fish", "lettuce",
                    "carrot", "tomato", "fruit", "apple", "orange", "drink", "soda"]

    def is_fridge(o):
        d = (o.description + " " + o.category).lower()
        if o.category in ("basket", "can", "bowl", "plate", "mug"):
            return False
        if "sauce can" in d or "soup" in d or "pudding" in d:
            return False
        return any(w in d for w in fridge_words)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2 - 0.01)

    def state():
        objs = robot.objects()
        b = next(o for o in objs if o.category == "basket")
        return b, [o for o in objs if o is not b and is_fridge(o)]

    for _ in range(4):
        basket, targets = state()
        todo = [o for o in targets if not in_basket(o, basket)]
        if not todo:
            break
        # tall items first so flat items are not buried/knocked out
        todo.sort(key=lambda o: -o.size[2])
        for o in todo:
            for _ in range(3):
                try:
                    cur = next((t for t in robot.objects()
                                if t.description == o.description), o)
                    robot.grasp(cur)
                    robot.place_on(basket)
                    basket, _ = state()
                    cur = next((t for t in robot.objects()
                                if t.description == o.description), cur)
                    if in_basket(cur, basket):
                        break
                except PrimitiveError:
                    continue
