def program(robot):
    bowl = plate = None
    for obj in robot.objects():
        if obj.category == "plate":
            plate = obj
        elif obj.category == "bowl" and "black" in obj.description.lower().split():
            if bowl is None or obj.pos[0] < bowl.pos[0]:
                bowl = obj
    robot.grasp(bowl)
    robot.place_on(plate)
