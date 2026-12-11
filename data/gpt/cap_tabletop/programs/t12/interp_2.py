def program(robot):
    for obj in robot.objects():
        if obj.category == "block" and obj.description == "red block":
            block = obj
        elif obj.category == "bowl" and obj.description == "green bowl":
            bowl = obj
    robot.grasp(block)
    robot.place_at(bowl.pos[0], bowl.pos[1])
