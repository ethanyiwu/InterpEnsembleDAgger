def program(robot):
    bowls = [o for o in robot.objects()
             if o.category == "bowl" and "black" in o.description.lower()]
    back = max(bowls, key=lambda o: o.pos[0])
    middle = next(b for b in bowls
                  if sum(o.pos[0] < b.pos[0] for o in bowls) == len(bowls) // 2)
    robot.grasp(middle)
    robot.place_on(back)
