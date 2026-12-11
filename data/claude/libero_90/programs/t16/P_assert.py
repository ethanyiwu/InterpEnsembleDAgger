def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and o.description == "black bowl"]
    assert len(bowls) == 3, f"expected exactly 3 black bowls, found {len(bowls)}"

    # Sort along the forward (x) axis: front = largest x, middle = median x.
    bowls_sorted = sorted(bowls, key=lambda o: o.pos[0])
    back, middle, front = bowls_sorted

    # The front/middle/back ordering must be unambiguous.
    min_gap = 0.03
    assert front.pos[0] - middle.pos[0] > min_gap, "front and middle bowls are not clearly separated in x"
    assert middle.pos[0] - back.pos[0] > min_gap, "middle and back bowls are not clearly separated in x"

    # Both bowls should be resting on the table (not already stacked).
    assert abs(front.pos[2] - middle.pos[2]) < 0.02, "bowls are not at the same height; one may already be stacked"

    robot.grasp(front)
    robot.place_on(middle)
