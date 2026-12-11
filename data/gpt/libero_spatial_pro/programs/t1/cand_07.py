def program(robot):
    objects = robot.objects()
    ramekin = next(o for o in objects if o.category == "ramekin")
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]
    def gap(b):
        return sum(max(0, abs(b.pos[i] - ramekin.pos[i]) -
                       (b.size[i] + ramekin.size[i]) / 2) ** 2
                   for i in (0, 1))
    bowls.sort(key=gap)
    plates = [o for o in objects if o.category == "plate"]
    plate = max(plates, key=lambda o: o.size[0] * o.size[1])
    robot.grasp(bowls[0])
    robot.place_on(plate)
