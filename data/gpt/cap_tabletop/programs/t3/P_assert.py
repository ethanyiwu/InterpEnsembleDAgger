def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and o.description.strip().lower() == "brown bowl"]
    assert len(bowls) == 1, "Expected exactly one brown bowl"

    cool = {"blue", "green", "cyan", "purple", "violet", "indigo", "teal", "turquoise"}
    other = {"red", "orange", "yellow", "pink", "brown", "gray", "grey", "black", "white"}
    targets = []
    for obj in objects:
        if obj.category == "block":
            words = obj.description.lower().split()
            assert len(words) == 2 and words[1] == "block", "Unexpected block description"
            assert words[0] in cool | other, "Unrecognized block color"
            if words[0] in cool:
                targets.append(obj)

    assert targets, "Expected at least one cool-colored block"
    for obj in targets:
        robot.grasp(obj)
        robot.place_on(bowls[0])
