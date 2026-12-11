def program(robot):
    bowls = [o for o in robot.objects()
             if o.category == "bowl" and "black" in o.description.lower()]
    middle = sorted(bowls, key=lambda o: o.pos[1])[len(bowls) // 2]
    back = max(bowls, key=lambda o: o.pos[0])
    if middle is not back:
        robot.grasp(middle)
        robot.place_on(back)
