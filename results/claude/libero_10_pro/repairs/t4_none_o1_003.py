def program(robot):
    objs = robot.objects()
    plates = sorted([o for o in objs if o.category == "plate"], key=lambda o: o.pos[1])
    right_plate, left_plate = plates[0], plates[-1]

    def find(desc):
        return next(o for o in robot.objects() if o.description == desc)

    def on_target(desc, target):
        p = find(desc).pos
        return (abs(p[0] - target.pos[0]) < target.size[0] / 2 + 0.01 and
                abs(p[1] - target.pos[1]) < target.size[1] / 2 + 0.01 and
                p[2] > target.pos[2])

    def move(desc, target):
        for _ in range(3):
            try:
                robot.grasp(find(desc))
            except PrimitiveError:
                continue
            robot.place_on(target)
            if on_target(desc, target):
                return
        raise PrimitiveError("failed to place " + desc)

    move("white mug", left_plate)
    move("yellow and white mug", right_plate)
