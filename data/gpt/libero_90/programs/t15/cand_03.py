def program(robot):
    bowls = [o for o in robot.objects()
             if o.category == "bowl" and "black" in o.description.lower()]
    axis = max(range(2), key=lambda i: max(o.pos[i] for o in bowls)
                                      - min(o.pos[i] for o in bowls))
    bowl = sorted(bowls, key=lambda o: o.pos[axis])[len(bowls) // 2]
    cabinet = next(o for o in robot.fixtures() if o.category == "cabinet")
    robot.grasp(bowl)
    robot.place_on(cabinet)
