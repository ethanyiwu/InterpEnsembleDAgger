def program(robot):
    objs = robot.objects()
    words = lambda o: set(o.description.lower().replace("-", " ").split())
    ocean = {"blue", "cyan", "teal", "turquoise", "aqua", "navy", "azure", "cerulean"}
    bowls = [o for o in objs if "bowl" in o.category.lower() and "yellow" in words(o)]
    if not bowls:
        return
    bowl = bowls[0]
    targets = [o for o in objs if "block" in o.category.lower() and words(o) & ocean]
    targets.sort(key=lambda o: math.dist(o.pos[:2], robot.gripper_pos()[:2]))
    for b in targets:
        for _ in range(3):
            try:
                robot.grasp(b)
            except PrimitiveError:
                continue
            robot.place_on(bowl)
            break
