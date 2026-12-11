def program(robot):
    objs = robot.objects()
    plate = [o for o in objs if "plate" in o.description.lower()][0]
    bowls = [o for o in objs if o.description.lower() == "black bowl"] or \
            [o for o in objs if "bowl" in o.description.lower()]
    front_bowl = sorted(bowls, key=lambda o: o.pos[0])[-1]
    robot.grasp(front_bowl)
    robot.place_on(plate)
