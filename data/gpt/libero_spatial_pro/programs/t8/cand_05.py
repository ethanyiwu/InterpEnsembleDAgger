def program(robot):
    objects = robot.objects()
    candidates = []
    for plate in objects:
        if plate.category != "plate":
            continue
        for bowl in objects:
            if bowl.category == "bowl" and "black" in bowl.description.lower():
                gaps = [
                    max(0, abs(bowl.pos[i] - plate.pos[i])
                        - (bowl.size[i] + plate.size[i]) / 2)
                    for i in (0, 1)
                ]
                distance = sum((bowl.pos[i] - plate.pos[i]) ** 2
                               for i in (0, 1))
                candidates.append((sum(g * g for g in gaps), distance,
                                   bowl, plate))
    _, _, bowl, plate = min(candidates, key=lambda c: c[:2])
    robot.grasp(bowl)
    robot.place_on(plate)
