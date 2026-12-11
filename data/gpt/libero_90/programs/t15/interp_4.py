def program(robot):
    bowls = []
    for obj in robot.objects():
        desc = obj.description.lower().replace("-", " ")
        if obj.category == "bowl" and any(
            color in desc for color in ("black", "dark gray", "dark grey", "charcoal")
        ):
            bowls.append(obj)
    bowls.sort(key=lambda obj: obj.pos[1])
    cabinet = next(obj for obj in robot.fixtures() if obj.category == "cabinet")
    robot.grasp(bowls[len(bowls) // 2])
    robot.place_on(cabinet)
