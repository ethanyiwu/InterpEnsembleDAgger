def program(robot):
    objs = robot.objects()
    mug = next(o for o in objs if o.description == "white mug")
    plates = [o for o in objs if o.category == "plate"]
    plate = max(plates, key=lambda p: p.pos[1] + p.size[1] / 2)
    robot.grasp(mug)
    robot.place_on(plate)
