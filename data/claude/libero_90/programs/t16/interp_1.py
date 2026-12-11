def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    bowls.sort(key=lambda o: o.pos[0])
    front = bowls[0]
    middle = bowls[len(bowls) // 2]
    robot.grasp(front)
    robot.place_on(middle)
