def program(robot):
    breakfast = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    def needs_placement(obj, basket):
        if obj.category == "basket":
            return False
        description = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        if not any(f" {item} " in description for item in breakfast):
            return False
        x, y, z = obj.pos
        bx, by, bz = basket.pos
        width, depth, height = basket.size
        return not (
            abs(x - bx) < width / 2
            and abs(y - by) < depth / 2
            and z >= bz - height / 2
            and z - obj.size[2] / 2 < bz + height / 2
        )

    for _ in range(3):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        pending = [obj for obj in objects if needs_placement(obj, basket)]
        if not pending:
            break
        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=True):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
