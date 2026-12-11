def program(robot):
    objs = robot.objects()

    def score(o):
        words = o.description.lower().split()
        if "white" not in words:
            return -1
        return 10 - len(words)

    mug = max((o for o in objs if o.category == "mug"), key=score)
    plate = sorted((o for o in objs if o.category == "plate"), key=lambda o: -o.pos[1])[0]
    for attempt in range(3):
        try:
            robot.grasp(mug)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
