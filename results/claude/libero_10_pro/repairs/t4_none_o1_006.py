def program(robot):
    objs = robot.objects()
    plates = sorted([o for o in objs if o.category == "plate"], key=lambda o: o.pos[1])
    right_plate, left_plate = plates[0], plates[-1]

    def find(desc):
        return next(o for o in robot.objects() if o.description == desc)

    def on(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2
                and o.pos[2] > t.pos[2])

    def move(desc, target):
        for _ in range(5):
            if on(find(desc), target):
                return
            try:
                robot.grasp(find(desc))
            except PrimitiveError:
                continue
            robot.place_on(target)

    for _ in range(2):
        move("white mug", left_plate)
        move("yellow and white mug", right_plate)
