def program(robot):
    objs = robot.objects()
    plates = [o for o in objs if o.category == "plate"]
    if len(plates) != 1:
        raise RuntimeError("Expected exactly one plate, found %d" % len(plates))
    plate = plates[0]

    def bbox_gap(a, b):
        gx = max(0.0, abs(a.pos[0] - b.pos[0]) - (a.size[0] + b.size[0]) / 2)
        gy = max(0.0, abs(a.pos[1] - b.pos[1]) - (a.size[1] + b.size[1]) / 2)
        return math.hypot(gx, gy)

    bowls = [o for o in objs
             if o.category == "bowl" and "black" in o.description.lower()]
    near = [b for b in bowls if bbox_gap(b, plate) < 0.05]
    if len(near) != 1:
        raise RuntimeError(
            "Ambiguous: %d black bowls are next to the plate (need exactly 1)" % len(near))

    robot.grasp(near[0])
    robot.place_on(plate)
