def program(robot):
    # The trace already targets the left and right plates under the stated
    # y-axis convention. The final mug positions or the success check are
    # needed to diagnose the failure and make a reliable correction.
    objects = robot.objects()
    plates = [obj for obj in objects if obj.category == "plate"]
    left = max(plates, key=lambda obj: obj.pos[1])
    right = min(plates, key=lambda obj: obj.pos[1])
    mugs = {obj.description: obj for obj in objects if obj.category == "mug"}

    for name, plate in (("white mug", left), ("yellow and white mug", right)):
        robot.grasp(mugs[name])
        robot.place_on(plate)
