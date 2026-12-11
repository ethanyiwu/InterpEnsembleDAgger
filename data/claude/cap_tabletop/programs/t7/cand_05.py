def program(robot):
    ocean_words = {"blue", "cyan", "teal", "turquoise", "aqua", "navy", "azure", "cerulean"}
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"
             and "yellow" in o.description.lower().split()]
    if not bowls:
        return
    bowl = bowls[0]

    def is_ocean(o):
        return o.category == "block" and bool(ocean_words & set(o.description.lower().split()))

    def in_bowl(o):
        return (abs(o.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(o.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    g = robot.gripper_pos()
    targets = sorted((o for o in objs if is_ocean(o) and not in_bowl(o)),
                     key=lambda o: math.hypot(o.pos[0] - g[0], o.pos[1] - g[1]))
    for b in targets:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(bowl)
                break
            except PrimitiveError:
                continue
