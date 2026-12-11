def program(robot):
    def find_mug():
        mugs = [o for o in robot.objects() if o.category == "mug"]
        target = {"yellow", "white"}
        return max(mugs, key=lambda o: len(target & set(o.description.lower().split())))

    plates = sorted((o for o in robot.objects() if o.category == "plate"), key=lambda o: -o.pos[1])
    right_plate = plates[-1]

    for _ in range(3):
        try:
            robot.grasp(find_mug())
            break
        except PrimitiveError:
            pass
    robot.place_on(right_plate)
