def program(robot):
    def find_red_mug():
        objs = robot.objects()
        cands = [o for o in objs if "red" in o.description.lower().split()]
        mugs = [o for o in cands if o.category == "mug"] or cands
        return mugs[0]

    plates = sorted((o for o in robot.objects() if o.category == "plate"),
                    key=lambda o: o.pos[1])
    target = plates[-1]

    for attempt in range(3):
        try:
            robot.grasp(find_red_mug())
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(target)
