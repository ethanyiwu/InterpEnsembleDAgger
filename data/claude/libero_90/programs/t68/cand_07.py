def program(robot):
    def find_mug():
        for o in robot.objects():
            words = set(o.description.lower().split())
            if o.category == "mug" and {"yellow", "white"} <= words:
                return o
        return None

    plates = sorted((o for o in robot.objects() if o.category == "plate"), key=lambda o: -o.pos[1])
    right_plate = plates[-1]

    for _ in range(3):
        try:
            robot.grasp(find_mug())
            break
        except PrimitiveError:
            pass
    robot.place_on(right_plate)
