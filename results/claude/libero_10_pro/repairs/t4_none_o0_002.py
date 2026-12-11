def program(robot):
    def find(desc):
        return next(o for o in robot.objects() if o.description == desc)

    def dist(a, b):
        return math.hypot(a[0] - b[0], a[1] - b[1])

    def grasp(desc):
        for i in range(3):
            try:
                robot.grasp(find(desc))
                return
            except PrimitiveError:
                if i == 2:
                    raise

    def free_spot(exclude):
        others = [o for o in robot.objects() if o.description != exclude]
        spots = [(-0.15 + 0.025 * i, -0.2 + 0.025 * j) for i in range(11) for j in range(17)]
        return max(spots, key=lambda s: min(dist(s, o.pos) for o in others))

    def plates():
        ps = sorted([o for o in robot.objects() if o.category == "plate"], key=lambda o: o.pos[1])
        return ps[-1], ps[0]  # left (larger y), right

    left_plate, right_plate = plates()
    yw = find("yellow and white mug")
    if dist(yw.pos, left_plate.pos) < 0.25:
        spot = free_spot("yellow and white mug")
        grasp("yellow and white mug")
        robot.place_at(*spot)

    left_plate, right_plate = plates()
    grasp("white mug")
    robot.place_on(left_plate)

    left_plate, right_plate = plates()
    grasp("yellow and white mug")
    robot.place_on(right_plate)
