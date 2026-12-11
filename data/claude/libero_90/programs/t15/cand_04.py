def program(robot):
    bowls = [o for o in robot.objects()
             if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in robot.objects() if o.category == "bowl"]

    def dist(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    # The middle bowl is the one with the smallest total distance to the others.
    middle = min(bowls, key=lambda b: sum(dist(b, o) for o in bowls))

    cabinet = next(f for f in robot.fixtures() if "cabinet" in f.category.lower()
                   or "cabinet" in f.description.lower())

    for _ in range(3):
        try:
            robot.grasp(middle)
            break
        except PrimitiveError:
            continue
    robot.place_on(cabinet)
