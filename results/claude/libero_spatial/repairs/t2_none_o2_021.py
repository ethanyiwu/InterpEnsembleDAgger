def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    plate = next(o for o in objs if o.category == "plate")
    # The table center is the origin of the table frame (x=0, y=0); object spread is biased
    # by where other objects happen to sit. Break near-ties by preferring the bowl farther from the plate.
    def score(o):
        d_center = math.hypot(o.pos[0], o.pos[1])
        d_plate = math.hypot(o.pos[0] - plate.pos[0], o.pos[1] - plate.pos[1])
        return d_center - 0.1 * d_plate
    bowl = min(bowls, key=score)
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
