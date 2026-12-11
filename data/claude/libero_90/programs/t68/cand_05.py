def program(robot):
    def find_mug():
        mugs = [o for o in robot.objects() if o.category == "mug"]
        return max(mugs, key=lambda o: ("yellow" in o.description) + ("white" in o.description))

    plates = sorted((o for o in robot.objects() if o.category == "plate"), key=lambda o: o.pos[1])
    right_plate = plates[0]

    for _ in range(3):
        try:
            robot.grasp(find_mug())
            break
        except PrimitiveError:
            pass
    robot.place_on(right_plate)
