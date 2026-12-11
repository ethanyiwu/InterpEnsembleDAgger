def program(robot):
    bowls = sorted([o for o in robot.objects() if o.description == "black bowl"],
                   key=lambda o: o.pos[0])
    front = bowls[-1]
    middle = bowls[len(bowls) // 2]
    robot.grasp(front)
    robot.place_on(middle)
