def program(robot):
    bowls = [o for o in robot.objects()
             if o.category == "bowl" and o.description == "black bowl"]
    assert len(bowls) == 3, f"expected 3 black bowls, found {len(bowls)}"

    # Order front-to-back along x (x points forward, away from the robot)
    bowls.sort(key=lambda o: o.pos[0])
    front, middle, back = bowls

    # Front/middle/back must be unambiguous along x
    min_gap = 0.03
    assert middle.pos[0] - front.pos[0] > min_gap, "front and middle bowls not clearly separated in x"
    assert back.pos[0] - middle.pos[0] > min_gap, "middle and back bowls not clearly separated in x"

    # Bowls should be resting on the table (not already stacked)
    zs = [b.pos[2] for b in bowls]
    assert max(zs) - min(zs) < 0.02, "bowls are not all at the same height (possibly stacked)"

    robot.grasp(middle)
    robot.place_on(back)
