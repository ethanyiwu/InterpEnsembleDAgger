def program(robot):
    breakfast = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    for tallest_first in (True, False, True):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        pending = []
        for obj in objects:
            if obj.category == "basket":
                continue
            words = obj.description.lower().replace("-", " ").split()
            description = " " + " ".join(words) + " "
            if any(f" {item} " in description for item in breakfast):
                if any(abs(p - b) > s / 2 for p, b, s in
                       zip(obj.pos, basket.pos, basket.size)):
                    pending.append(obj)

        if not pending:
            return
        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=tallest_first):
            robot.grasp(obj)
            robot.place_on(basket)
