def program(robot):
    bowls = sorted(
        [o for o in robot.objects()
         if o.category == "bowl" and o.description == "black bowl"],
        key=lambda o: o.pos[0]
    )
    assert len(bowls) == 3
    front, middle, back = bowls
    assert front.pos[0] < middle.pos[0] < back.pos[0]
    assert robot.gripper_pos()[0] < front.pos[0]
    robot.grasp(front)
    robot.place_on(middle)
