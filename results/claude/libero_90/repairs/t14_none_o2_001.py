def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    plate = next(o for o in robot.objects() if o.category == "plate")

    ordered = sorted(bowls, key=lambda b: b.pos[0])
    target = ordered[len(ordered) // 2]

    for _ in range(3):
        try:
            robot.grasp(target)
            break
        except PrimitiveError:
            continue
    robot.place_on(plate)
