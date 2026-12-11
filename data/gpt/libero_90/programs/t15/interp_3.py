def program(robot):
    bowls = [o for o in robot.objects()
             if o.category == "bowl" and "black" in o.description.lower()]
    cx = sum(o.pos[0] for o in bowls) / len(bowls)
    cy = sum(o.pos[1] for o in bowls) / len(bowls)
    bowl = min(bowls, key=lambda o: (o.pos[0] - cx)**2 + (o.pos[1] - cy)**2)
    cabinet = next(o for o in robot.fixtures() if o.category == "cabinet")
    robot.grasp(bowl)
    robot.place_on(cabinet)
