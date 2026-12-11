def program(robot):
    objs = robot.objects()
    plates = sorted([o for o in objs if o.category == "plate"], key=lambda o: o.pos[1])
    right_plate, left_plate = plates[0], plates[-1]

    def find(desc):
        return next(o for o in robot.objects() if o.description == desc)

    def grasp(obj):
        for i in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                if i == 2:
                    raise

    def dist(a, b):
        return math.hypot(a[0] - b[0], a[1] - b[1])

    yw = find("yellow and white mug")
    if dist(yw.pos, left_plate.pos) < 0.25:
        others = [o for o in objs if o.description != "yellow and white mug"]
        spots = [(-0.2 + 0.05 * i, -0.4 + 0.05 * j) for i in range(9) for j in range(17)]
        spot = max(spots, key=lambda s: min(dist(s, o.pos) for o in others))
        grasp(yw)
        robot.place_at(*spot)

    grasp(find("white mug"))
    robot.place_on(left_plate)
    grasp(find("yellow and white mug"))
    robot.place_on(right_plate)
