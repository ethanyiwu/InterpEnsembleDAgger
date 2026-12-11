def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    def find_mug():
        mugs = [o for o in robot.objects() if o.category == "mug"]
        exact = [o for o in mugs if o.description.lower().strip() == "white mug"]
        if exact:
            return exact[0]
        return next(o for o in mugs if "white" in o.description.lower())

    is_plate = lambda o: o.category == "plate"
    is_pudding = lambda o: "pudding" in o.description.lower()

    def pick(getter):
        for _ in range(3):
            try:
                robot.grasp(getter())
                return
            except PrimitiveError:
                pass
        robot.grasp(getter())

    pick(find_mug)
    robot.place_on(find(is_plate))

    pick(lambda: find(is_pudding))
    plate = find(is_plate)
    pudding = find(is_pudding)
    offset = plate.size[1] / 2 + max(pudding.size[0], pudding.size[1]) / 2 + 0.03
    # y points left, so "right of the plate" is the -y direction
    robot.place_at(plate.pos[0], plate.pos[1] - offset)
