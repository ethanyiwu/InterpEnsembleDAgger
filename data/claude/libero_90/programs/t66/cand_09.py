def program(robot):
    def find_red_mug():
        mugs = [o for o in robot.objects() if o.category == "mug"]
        for o in mugs:
            if "red" in o.description.lower().split():
                return o
        return mugs[0]

    plates = sorted((o for o in robot.objects() if o.category == "plate"),
                    key=lambda o: o.pos[1])
    target = plates[0]  # right = smallest y (y points left)

    for attempt in range(3):
        try:
            robot.grasp(find_red_mug())
            break
        except Exception:
            if attempt == 2:
                raise
    robot.place_on(target)
