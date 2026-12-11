def program(robot):
    ocean_words = {"blue", "cyan", "teal", "turquoise", "aqua", "navy", "azure", "cerulean", "sea", "ocean"}

    def color_words(o):
        words = o.description.lower().replace("-", " ").split()
        return set(w for w in words if w != o.category.lower())

    objs = robot.objects()
    bowls = [o for o in objs if o.category.lower() == "bowl" and "yellow" in color_words(o)]
    if not bowls:
        return
    bowl = bowls[0]

    targets = [o for o in objs
               if o.category.lower() == "block" and color_words(o) & ocean_words]
    targets.sort(key=lambda o: math.hypot(o.pos[0] - bowl.pos[0], o.pos[1] - bowl.pos[1]))

    for blk in targets:
        attempts = 0
        while attempts < 3:
            attempts += 1
            try:
                robot.grasp(blk)
                robot.place_on(bowl)
                break
            except Exception:
                continue
