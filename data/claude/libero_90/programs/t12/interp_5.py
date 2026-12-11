def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    plate = next(o for o in objs if o.category == "plate")
    mean_x = sum(b.pos[0] for b in bowls) / len(bowls)
    targets = [b for b in bowls if "black" in b.description and b.pos[0] > mean_x]
    for b in targets:
        robot.grasp(b)
        robot.place_on(plate)
