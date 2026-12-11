def program(robot):
    bowls = sorted(
        (o for o in robot.objects() if o.category == "bowl"),
        key=lambda o: o.pos[0]
    )
    if len(bowls) < 3:
        return
    middle, back = bowls[len(bowls) // 2], bowls[-1]
    if all("black" in o.description.lower().split() for o in (middle, back)):
        robot.grasp(middle)
        robot.place_on(back)
