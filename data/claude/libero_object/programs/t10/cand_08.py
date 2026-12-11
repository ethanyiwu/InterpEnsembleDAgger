def program(robot):
    objs = robot.objects()
    basket = max(objs, key=lambda o: o.size[0] * o.size[1] * o.size[2]
                 if "basket" in o.description.lower() else -1)
    foods = [o for o in objs if o is not basket and
             o.description.lower().rstrip().endswith(" can")]
    if not foods:
        foods = [o for o in objs if o is not basket and
                 abs(o.size[0] - o.size[1]) < 0.01 and 0.05 < o.size[0] < 0.08
                 and 0.06 < o.size[2] < 0.1]
    for food in sorted(foods, key=lambda o: math.dist(o.pos[:2], basket.pos[:2])):
        for _ in range(3):
            try:
                robot.grasp(food)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
