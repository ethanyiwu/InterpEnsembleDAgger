def program(robot):
    objects = robot.objects()
    plates = [o for o in objects if o.category == "plate"]
    bowls = [o for o in objects
             if o.category == "bowl" and o.description.strip().lower() == "black bowl"]
    assert len(plates) == 1, "Expected exactly one plate"
    assert bowls, "Expected a black bowl"
    plate = plates[0]

    def distance(bowl):
        return math.hypot(bowl.pos[0] - plate.pos[0],
                          bowl.pos[1] - plate.pos[1])

    bowls.sort(key=distance)
    bowl = bowls[0]
    d = distance(bowl)
    assert len(bowls) == 1 or d + 1e-6 < distance(bowls[1]), "Ambiguous bowl"
    assert 0 < d <= max(plate.size[:2]) + max(bowl.size[:2]), "Bowl is not nearby"
    assert abs(bowl.pos[2] - bowl.size[2] / 2 -
               plate.pos[2] + plate.size[2] / 2) < 0.02, "Different support heights"

    robot.grasp(bowl)
    robot.place_on(plate)
