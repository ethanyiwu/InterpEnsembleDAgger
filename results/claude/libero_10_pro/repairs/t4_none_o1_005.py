def program(robot):
    objs = robot.objects()
    plates = sorted([o for o in objs if o.category == "plate"], key=lambda o: o.pos[1])
    right_plate, left_plate = plates[0], plates[-1]

    def find(desc):
        return next(o for o in robot.objects() if o.description == desc)

    def move(desc, target):
        for _ in range(4):
            try:
                robot.grasp(find(desc))
            except PrimitiveError:
                continue
            robot.place_on(target)
            return

    move("white mug", left_plate)
    move("yellow and white mug", right_plate)
