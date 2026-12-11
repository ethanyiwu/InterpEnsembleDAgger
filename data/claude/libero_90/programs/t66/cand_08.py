def program(robot):
    def find_mug():
        objs = robot.objects()
        mugs = [o for o in objs if o.category == "mug"]
        exact = [o for o in mugs if o.description.lower().split() == ["red", "mug"]]
        reds = exact or [o for o in mugs if "red" in o.description.lower().split()]
        return (reds or mugs)[0]

    plates = sorted((o for o in robot.objects() if o.category == "plate"), key=lambda o: o.pos[1])
    target = plates[0]

    for attempt in range(3):
        mug = find_mug()
        try:
            robot.grasp(mug)
            break
        except Exception:
            if attempt == 2:
                raise
    robot.place_on(target)
