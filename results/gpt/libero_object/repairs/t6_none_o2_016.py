def program(robot):
    breakfast = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|oats|"
        "pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|bagels|"
        "croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    for attempt in range(3):
        objects = robot.objects()
        basket = next((obj for obj in objects if obj.category == "basket"), None)
        if basket is None:
            return

        pending = []
        for obj in objects:
            if obj.category == "basket":
                continue
            words = "".join(c if c.isalnum() else " " for c in obj.description.lower())
            description = " " + " ".join(words.split()) + " "
            if any(f" {item} " in description for item in breakfast):
                if not all(abs(p - b) <= s / 2
                           for p, b, s in zip(obj.pos, basket.pos, basket.size)):
                    pending.append(obj)

        if not pending:
            return
        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=attempt != 1):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
