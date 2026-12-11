def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    plates = [o for o in objs if o.category == "plate"]

    # Scene assumptions
    assert len(bowls) >= 2, f"expected several black bowls, found {len(bowls)}"
    assert len(plates) == 1, f"expected exactly one plate, found {len(plates)}"

    # "Back" = farthest from the robot = largest x (x points forward)
    bowls.sort(key=lambda o: o.pos[0], reverse=True)
    back, runner_up = bowls[0], bowls[1]
    assert back.pos[0] - runner_up.pos[0] > 0.03, "back bowl is not clearly farther back than the others"

    plate = plates[0]
    # The target bowl should not already be sitting on the plate
    assert math.hypot(back.pos[0] - plate.pos[0], back.pos[1] - plate.pos[1]) > 0.05, \
        "back bowl already appears to be on the plate"

    robot.grasp(back)
    robot.place_on(plate)
