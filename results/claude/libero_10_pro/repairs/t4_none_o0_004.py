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

    def plates():
        ps = sorted([o for o in robot.objects() if o.category == "plate"], key=lambda o: o.pos[1])
        return ps[0], ps[-1]  # left (smaller y, as seen from the camera), right

    def move(desc, side):
        left_plate, right_plate = plates()
        grasp(desc)
        robot.place_on(left_plate if side == "left" else right_plate)

    left_plate, right_plate = plates()
    white = find("white mug")
    yw = find("yellow and white mug")
    if dist(yw.pos, left_plate.pos) < 0.1:
        move("yellow and white mug", "right")
        move("white mug", "left")
    else:
        move("white mug", "left")
        move("yellow and white mug", "right")
