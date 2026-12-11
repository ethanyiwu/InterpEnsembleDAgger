def program(robot):
    def find_mug():
        mugs = [o for o in robot.objects() if o.category == "mug"]
        return max(mugs, key=lambda o: ("yellow" in o.description.lower()) * 2 + ("white" in o.description.lower()))

    plates = sorted((o for o in robot.objects() if o.category == "plate"), key=lambda o: o.pos[1])
    right_plate = plates[0]

    for _ in range(3):
        try:
            robot.grasp(find_mug())
            break
        except Exception:
            continue
    robot.place_on(right_plate)
