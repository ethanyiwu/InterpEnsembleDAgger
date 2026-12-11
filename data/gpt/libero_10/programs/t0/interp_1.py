def program(robot):
    objects = robot.objects()
    soup = next(o for o in objects if "alphabet soup" in o.description.lower())
    sauce = next(o for o in objects if "tomato sauce" in o.description.lower())
    baskets = [
        b for b in objects if b.category == "basket"
        and max(soup.size[2], sauce.size[2]) < b.size[2]
        and (
            soup.size[0] + sauce.size[0] < b.size[0]
            and max(soup.size[1], sauce.size[1]) < b.size[1]
            or max(soup.size[0], sauce.size[0]) < b.size[0]
            and soup.size[1] + sauce.size[1] < b.size[1]
        )
    ]
    basket = max(baskets, key=lambda b: b.size[0] * b.size[1] * b.size[2])
    for obj in (soup, sauce):
        robot.grasp(obj)
        robot.place_on(basket)
