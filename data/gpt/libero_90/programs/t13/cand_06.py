def program(robot):
    front_bowl = plate = None
    for obj in robot.objects():
        if obj.category == "plate":
            plate = obj
        elif obj.category == "bowl" and "black" in obj.description.lower():
            if front_bowl is None or obj.pos[0] < front_bowl.pos[0]:
                front_bowl = obj
    robot.grasp(front_bowl)
    robot.place_on(plate)
