def program(robot):
    objects = robot.objects()
    plates = [o for o in objects if o.category == "plate"]
    mugs = {
        frozenset(o.description.lower().split()): o
        for o in objects if o.category == "mug"
    }
    left = max(plates, key=lambda o: o.pos[1])
    right = min(plates, key=lambda o: o.pos[1])
    for words, plate in [
        ("white mug", left),
        ("yellow and white mug", right),
    ]:
        robot.grasp(mugs[frozenset(words.split())])
        robot.place_on(plate)
