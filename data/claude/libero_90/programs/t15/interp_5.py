def program(robot):
    objs = robot.objects()
    cx = sum(o.pos[0] for o in objs) / len(objs)
    cy = sum(o.pos[1] for o in objs) / len(objs)
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0] - cx, o.pos[1] - cy))
    cabinet = next(f for f in robot.fixtures() if "cabinet" in f.category.lower() or "cabinet" in f.description.lower())
    robot.grasp(bowl)
    robot.place_on(cabinet)
