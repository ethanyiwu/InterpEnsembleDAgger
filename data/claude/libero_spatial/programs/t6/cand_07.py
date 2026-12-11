def program(robot):
    objs = robot.objects()
    box = [o for o in objs if "box" in o.category or "cookie" in o.description][0]
    plate = [o for o in objs if "plate" in o.description][0]

    def gap(o):
        dx = max(0.0, abs(o.pos[0] - box.pos[0]) - (o.size[0] + box.size[0]) / 2)
        dy = max(0.0, abs(o.pos[1] - box.pos[1]) - (o.size[1] + box.size[1]) / 2)
        return dx * dx + dy * dy

    bowls = sorted((o for o in objs if "bowl" in o.description and "black" in o.description), key=gap)
    robot.grasp(bowls[0])
    robot.place_on(plate)
