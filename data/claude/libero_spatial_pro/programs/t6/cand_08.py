def program(robot):
    objs = robot.objects()
    box = next(o for o in objs if "cookie" in (o.category + " " + o.description).lower())
    plate = next(o for o in objs if "plate" in (o.category + " " + o.description).lower())

    def gap(o):
        # edge-to-edge distance between bounding boxes in the table plane
        gx = max(0.0, abs(o.pos[0] - box.pos[0]) - (o.size[0] + box.size[0]) / 2)
        gy = max(0.0, abs(o.pos[1] - box.pos[1]) - (o.size[1] + box.size[1]) / 2)
        return math.sqrt(gx * gx + gy * gy)

    bowls = [o for o in objs if "bowl" in o.description.lower() and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in objs if o.category == "bowl"]
    bowl = sorted(bowls, key=lambda o: (gap(o), abs(o.pos[2] - box.pos[2])))[0]
    robot.grasp(bowl)
    robot.place_on(plate)
