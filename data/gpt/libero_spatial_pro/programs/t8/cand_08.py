def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]
    plates = [o for o in objects if o.category == "plate"]

    def proximity(pair):
        b, p = pair
        gaps = [max(0, abs(b.pos[i] - p.pos[i])
                    - (b.size[i] + p.size[i]) / 2) for i in (0, 1)]
        return (sum(g * g for g in gaps),
                sum((b.pos[i] - p.pos[i]) ** 2 for i in (0, 1)))

    bowl, plate = min(((b, p) for b in bowls for p in plates),
                      key=proximity)
    robot.grasp(bowl)
    robot.place_on(plate)
