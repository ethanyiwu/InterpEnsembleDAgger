def program(robot):
    objects = robot.objects()
    plates = sorted(
        (obj for obj in objects if obj.category == "plate"),
        key=lambda obj: obj.pos[1],
    )
    mugs = {obj.description: obj for obj in objects if obj.category == "mug"}
    for name, plate in (("white mug", plates[-1]), ("yellow and white mug", plates[0])):
        robot.grasp(mugs[name])
        robot.place_on(plate)
