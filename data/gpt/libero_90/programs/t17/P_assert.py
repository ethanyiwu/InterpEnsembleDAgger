def program(robot):
    bowls = sorted(
        [o for o in robot.objects()
         if o.category == "bowl" and o.description == "black bowl"],
        key=lambda o: o.pos[0]
    )
    assert len(bowls) == 3, "Expected three black bowls"
    assert bowls[0].pos[0] < bowls[1].pos[0] < bowls[2].pos[0], \
        "Expected distinct front, middle, and back positions"
    robot.grasp(bowls[1])
    robot.place_on(bowls[2])
