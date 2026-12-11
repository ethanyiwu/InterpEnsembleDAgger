def program(robot):
    objects = robot.objects()
    bowls = [
        o for o in objects
        if o.category == "bowl" and "black" in o.description.lower()
    ]
    plate = next(o for o in objects if o.category == "plate")

    def distance_sum(bowl):
        x, y, _ = bowl.pos
        return sum(math.hypot(x - o.pos[0], y - o.pos[1]) for o in bowls)

    robot.grasp(min(bowls, key=distance_sum))
    robot.place_on(plate)
