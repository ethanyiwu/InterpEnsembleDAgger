def program(robot):
    bowls = sorted([o for o in robot.objects() if o.description == "black bowl"], key=lambda o: o.pos[0])
    back, middle = bowls[0], bowls[1]
    robot.grasp(middle)
    robot.place_on(back)
