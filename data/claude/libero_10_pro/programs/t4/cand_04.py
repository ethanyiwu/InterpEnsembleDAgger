def program(robot):
    objs = robot.objects()
    plates = sorted([o for o in objs if o.category == "plate"], key=lambda o: o.pos[1])
    right_plate, left_plate = plates[0], plates[-1]

    def find(desc):
        for o in objs:
            if o.description == desc:
                return o
        for o in objs:
            if o.category == "mug" and desc in o.description:
                return o

    def move(obj, target):
        for _ in range(3):
            try:
                robot.grasp(obj)
                robot.place_on(target)
                return
            except PrimitiveError:
                pass

    move(find("white mug"), left_plate)
    move(find("yellow and white mug"), right_plate)
