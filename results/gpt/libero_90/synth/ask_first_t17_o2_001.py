def program(robot):
    bowls = [obj for obj in robot.objects()
             if obj.category == "bowl" and "black" in obj.description.lower()]
    bowls.sort(key=lambda obj: obj.pos[0])
    robot.grasp(bowls[len(bowls) // 2])
    robot.place_on(bowls[-1])
