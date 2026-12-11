def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and o.description == "black bowl"]
    ramekins = [o for o in objects if o.category == "ramekin"]
    plates = [o for o in objects if o.category == "plate"]
    assert bowls and len(ramekins) == 1 and len(plates) == 1

    def distance(bowl):
        return math.hypot(bowl.pos[0] - ramekins[0].pos[0],
                          bowl.pos[1] - ramekins[0].pos[1])

    assert all(math.isfinite(distance(b)) for b in bowls)
    bowls.sort(key=distance)
    assert distance(bowls[0]) < 0.20, "No black bowl next to ramekin"
    assert len(bowls) == 1 or distance(bowls[1]) > distance(bowls[0]) + 1e-6, \
        "Ambiguous black bowl"
    robot.grasp(bowls[0])
    robot.place_on(plates[0])
