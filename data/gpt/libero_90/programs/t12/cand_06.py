def program(robot):
    objects = sorted(robot.objects(), key=lambda o: o.pos[0], reverse=True)
    bowls = [o for o in objects if o.description.lower() == "black bowl"]
    plates = [o for o in objects if o.category == "plate"]
    robot.grasp(bowls[0])
    robot.place_on(plates[0])
