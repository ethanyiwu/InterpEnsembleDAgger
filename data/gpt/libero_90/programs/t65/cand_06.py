def program(robot):
    objects = sorted(robot.objects(), key=lambda obj: obj.pos[1], reverse=True)
    plates = [obj for obj in objects if obj.category == "plate"]
    for obj in objects:
        if obj.category == "mug" and "red" in obj.description.lower().split():
            robot.grasp(obj)
            robot.place_on(plates[0])
            return
