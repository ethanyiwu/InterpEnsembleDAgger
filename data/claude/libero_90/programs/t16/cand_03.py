def program(robot):
    bowls = sorted([o for o in robot.objects() if o.description == "black bowl"],
                   key=lambda o: o.pos[0], reverse=True)
    front = bowls[0]
    middle = bowls[len(bowls) // 2] if len(bowls) > 2 else bowls[1]
    robot.grasp(front)
    robot.place_on(middle)
