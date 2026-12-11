def program(robot):
    objs = robot.objects()
    basket = max((o for o in objs if "basket" in o.description), key=lambda o: o.size[0] * o.size[1])
    cans = [o for o in objs if o.description.strip().lower().endswith("can")]
    for can in sorted(cans, key=lambda o: math.dist(o.pos[:2], basket.pos[:2])):
        for _ in range(3):
            try:
                robot.grasp(can)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
