def program(robot):
    bowls = sorted(
        [o for o in robot.objects() if o.category == "bowl" and "black" in o.description],
        key=lambda o: o.pos[0],
    )
    front = bowls[-1]
    middle = bowls[len(bowls) // 2] if len(bowls) >= 3 else bowls[0]
    for _ in range(3):
        try:
            robot.grasp(front)
            break
        except PrimitiveError:
            continue
    robot.place_on(middle)
