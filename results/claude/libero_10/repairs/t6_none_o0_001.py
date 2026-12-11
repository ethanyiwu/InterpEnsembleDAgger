def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    def pick(o):
        for _ in range(3):
            try:
                robot.grasp(o)
                return
            except PrimitiveError:
                pass
        robot.grasp(o)

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pudding = lambda o: "pudding" in o.description.lower()

    pick(find(is_mug))
    robot.place_on(find(is_plate))

    plate = find(is_plate)
    pudding = find(is_pudding)
    pick(pudding)
    plate = find(is_plate)
    offset = plate.size[1] / 2 + pudding.size[1] / 2 + 0.03
    robot.place_at(plate.pos[0], plate.pos[1] - offset)
