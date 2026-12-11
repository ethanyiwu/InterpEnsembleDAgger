def program(robot):
    objs = robot.objects()
    plates = sorted([o for o in objs if o.category == "plate"], key=lambda o: o.pos[1])
    # "left"/"right" are from the viewer's perspective (facing the robot), so smaller y is left
    left_plate, right_plate = plates[0], plates[-1]

    def find(desc):
        return next(o for o in objs if o.description == desc)

    def move(obj, target):
        for i in range(3):
            try:
                robot.grasp(obj)
                break
            except PrimitiveError:
                if i == 2:
                    raise
        robot.place_on(target)

    move(find("white mug"), left_plate)
    move(find("yellow and white mug"), right_plate)
