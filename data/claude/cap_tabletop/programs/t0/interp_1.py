def program(robot):
    warm = {"red", "orange", "yellow"}
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "gray" in o.description.lower())
    for o in objs:
        if o.category != "block":
            continue
        words = o.description.lower().split()
        if len(words) == 2 and words[0] in warm and words[1] == "block":
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(bowl)
                    break
                except PrimitiveError:
                    continue
