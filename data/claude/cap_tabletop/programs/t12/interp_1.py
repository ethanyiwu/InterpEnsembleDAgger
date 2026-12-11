def program(robot):
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "green" in o.description.lower().split())
    reds = [o for o in objs if o.category == "block"
            and o.description.lower().replace("block", "").strip() == "red"]
    for b in reds:
        try:
            robot.grasp(b)
        except PrimitiveError:
            continue
        robot.place_on(bowl)
