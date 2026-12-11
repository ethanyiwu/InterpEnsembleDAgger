def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    plates = [o for o in objs if o.category == "plate"]
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0], o.pos[1]))
    plate = min(plates, key=lambda p: math.hypot(p.pos[0] - bowl.pos[0], p.pos[1] - bowl.pos[1]))
    robot.grasp(bowl)
    robot.place_on(plate)
