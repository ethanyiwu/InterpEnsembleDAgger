def program(robot):
    objects = sorted(robot.objects(), key=lambda obj: obj.pos[0])
    bowl = next(obj for obj in objects
                if obj.category == "bowl" and "black" in obj.description.lower())
    plate = next(obj for obj in objects if obj.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
