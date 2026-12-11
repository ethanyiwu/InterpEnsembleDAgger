def program(robot):
    WARM = {"red", "orange", "yellow"}
    COOL = {"blue", "green", "cyan", "purple", "gray", "white", "black"}

    objs = robot.objects()

    gray_bowls = [o for o in objs if o.category == "bowl" and o.description == "gray bowl"]
    assert len(gray_bowls) == 1, "expected exactly one gray bowl"
    bowl = gray_bowls[0]

    blocks = [o for o in objs if o.category == "block"]
    assert len(blocks) > 0, "expected at least one block"
    for b in blocks:
        words = b.description.split()
        assert len(words) == 2 and words[1] == "block", "unexpected block description: " + b.description
        assert words[0] in WARM | COOL, "block color not classifiable as warm/cool: " + b.description

    warm_blocks = [b for b in blocks if b.description.split()[0] in WARM]
    assert len(warm_blocks) > 0, "expected at least one warm-colored block"

    bx, by, _ = bowl.pos
    for b in warm_blocks:
        assert math.hypot(b.pos[0] - bx, b.pos[1] - by) > 1e-3 or b.pos[2] > bowl.pos[2], "block location ambiguous"
        robot.grasp(b)
        robot.place_on(bowl)
