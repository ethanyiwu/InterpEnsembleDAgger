def program(robot):
    bowls = [o for o in robot.objects()
             if o.category == "bowl" and "black" in o.description.lower().split()]
    cabinets = [o for o in robot.fixtures() if o.category == "cabinet"]
    assert len(bowls) == 3, "Expected three black bowls"
    assert len(cabinets) == 1, "Expected one cabinet"
    bowls.sort(key=lambda o: o.pos[1])
    assert bowls[0].pos[1] < bowls[1].pos[1] < bowls[2].pos[1], \
        "Expected a unique middle bowl along the left-right axis"
    robot.grasp(bowls[1])
    robot.place_on(cabinets[0])
