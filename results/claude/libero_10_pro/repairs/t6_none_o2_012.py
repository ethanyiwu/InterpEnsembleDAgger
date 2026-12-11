def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pudding = lambda o: "pudding" in o.description.lower()

    def pick(pred):
        for _ in range(3):
            try:
                robot.grasp(find(pred))
                return
            except PrimitiveError:
                pass
        robot.grasp(find(pred))

    mug_dy = find(is_mug).size[1]
    pick(is_mug)
    robot.place_on(find(is_plate))

    pick(is_pudding)
    plate = find(is_plate)
    pudding = find(is_pudding)
    half = max(plate.size[1], mug_dy) / 2
    offset = half + max(pudding.size[0], pudding.size[1]) / 2 + 0.03
    # +y is left, so "right of the plate" is -y
    robot.place_at(plate.pos[0], plate.pos[1] - offset)
