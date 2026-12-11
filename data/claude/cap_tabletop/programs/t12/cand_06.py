def program(robot):
    objs = robot.objects()
    def pick(cat, color):
        cands = [o for o in objs if o.category == cat]
        for o in cands:
            if color in o.description.lower().split():
                return o
        return next((o for o in objs if color in o.description.lower() and cat in o.description.lower()), None)
    block = pick("block", "red")
    bowl = pick("bowl", "green")
    for attempt in range(3):
        try:
            robot.grasp(block)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(bowl)
