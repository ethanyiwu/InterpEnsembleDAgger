def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    bowls.sort(key=lambda o: o.pos[1])
    middle = bowls[len(bowls) // 2]
    rest = [b for b in bowls if b is not middle]
    target = max(rest, key=lambda o: o.pos[0])
    robot.grasp(middle)
    robot.place_on(target)
