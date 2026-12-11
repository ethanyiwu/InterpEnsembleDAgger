def program(robot):
    objs = robot.objects()
    plates = [o for o in objs if o.category == "plate"]
    mugs = [o for o in objs if o.category == "mug"]
    left_plate = max(plates, key=lambda o: o.pos[1])
    right_plate = min(plates, key=lambda o: o.pos[1])

    def mug_with(words):
        return next(m for m in mugs if set(m.description.split()) - {"mug", "and"} == words)

    def move(obj, target):
        for attempt in range(3):
            try:
                robot.grasp(obj)
                break
            except PrimitiveError:
                if attempt == 2:
                    raise
        robot.place_on(target)

    move(mug_with({"white"}), left_plate)
    move(mug_with({"yellow", "white"}), right_plate)
