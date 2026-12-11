def program(robot):
    bowls = sorted([o for o in robot.objects() if o.category == "bowl" and "black" in o.description],
                   key=lambda o: o.pos[0])
    middle = bowls[len(bowls) // 2]
    back = bowls[-1]
    robot.grasp(middle)
    robot.place_on(back)
