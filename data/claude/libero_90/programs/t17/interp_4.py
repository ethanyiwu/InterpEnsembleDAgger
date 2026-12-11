def program(robot):
    base = (-0.66, 0.0)  # approximate robot base position (behind the table, facing +x)
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    bowls.sort(key=lambda o: math.hypot(o.pos[0] - base[0], o.pos[1] - base[1]))
    middle = bowls[(len(bowls) - 1) // 2]
    back = bowls[-1]
    robot.grasp(middle)
    robot.place_on(back)
