def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "blue" in o.description.lower()]
    assert len(bowls) == 1, "expected exactly one blue bowl"
    bowl = bowls[0]

    sun_colors = ("yellow", "orange", "gold")
    blocks = [o for o in objs if o.category == "block"
              and any(c in o.description.lower() for c in sun_colors)]
    assert len(blocks) >= 1, "expected at least one sun-colored block"

    for b in blocks:
        robot.grasp(b)
        robot.place_on(bowl)
