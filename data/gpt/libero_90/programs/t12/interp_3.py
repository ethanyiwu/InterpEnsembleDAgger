def program(robot):
    objects = robot.objects()
    cabinet = next(f for f in robot.fixtures() if f.category == "cabinet")
    plate = next(o for o in objects if o.category == "plate")

    def distance_squared(o):
        return sum(max(abs(o.pos[i] - cabinet.pos[i]) - cabinet.size[i] / 2, 0) ** 2
                   for i in (0, 1))

    bowl = min((o for o in objects
                if o.category == "bowl" and "black" in o.description.lower()),
               key=distance_squared)
    robot.grasp(bowl)
    robot.place_on(plate)
