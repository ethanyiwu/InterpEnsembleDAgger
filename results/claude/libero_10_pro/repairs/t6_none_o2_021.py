def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    def white_mug():
        mugs = [o for o in robot.objects() if o.category == "mug" and "white" in o.description.lower()]
        exact = [o for o in mugs if o.description.lower().strip() == "white mug"]
        return (exact or mugs)[0]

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

    pick(white_mug)
    robot.place_on(find(is_plate))

    pick(lambda: find(is_pudding))
    plate = find(is_plate)
    pudding = find(is_pudding)
    offset = plate.size[1] / 2 + max(pudding.size[0], pudding.size[1]) / 2 + 0.03
    # +y is left, so "right of the plate" is -y
    robot.place_at(plate.pos[0], plate.pos[1] - offset)
