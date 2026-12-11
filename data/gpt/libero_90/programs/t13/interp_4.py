def program(robot):
    objects = robot.objects()
    cabinet = next(f for f in robot.fixtures() if f.category == "cabinet")
    cx = sum(o.pos[0] for o in objects) / len(objects)
    cy = sum(o.pos[1] for o in objects) / len(objects)
    dx, dy = cx - cabinet.pos[0], cy - cabinet.pos[1]
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]
    bowl = max(bowls, key=lambda o: o.pos[0] * dx + o.pos[1] * dy)
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
