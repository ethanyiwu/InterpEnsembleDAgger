def program(robot):
    objects = robot.objects()
    names = [(" ".join(o.description.lower().split()), o) for o in objects]
    bowl = [o for name, o in names if name == "yellow bowl"][0]
    for name, obj in names:
        if name == "blue block":
            robot.grasp(obj)
            robot.place_on(bowl)
