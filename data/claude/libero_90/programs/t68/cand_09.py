def program(robot):
    def find_mug():
        return max((o for o in robot.objects() if o.category == "mug"),
                   key=lambda o: len({"yellow", "white"} & set(o.description.lower().split())))

    plates = sorted((o for o in robot.objects() if o.category == "plate"), key=lambda o: o.pos[1])
    right_plate = plates[0]

    for _ in range(3):
        try:
            robot.grasp(find_mug())
            break
        except PrimitiveError:
            pass
    robot.place_on(right_plate)
