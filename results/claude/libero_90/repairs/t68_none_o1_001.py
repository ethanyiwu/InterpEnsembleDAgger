def program(robot):
    def find_mug():
        return next(o for o in robot.objects() if o.category == "mug" and "yellow" in o.description and "white" in o.description)
    objs = robot.objects()
    mug = find_mug()
    plate = min((o for o in objs if o.category == "plate"), key=lambda o: o.pos[1] - o.pos[0])
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except PrimitiveError:
            mug = find_mug()
    robot.place_on(plate)
