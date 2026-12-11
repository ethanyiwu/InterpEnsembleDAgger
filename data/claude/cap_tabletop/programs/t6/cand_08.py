def program(robot):
    ocean_words = {"blue", "cyan", "teal", "turquoise", "aqua", "navy", "azure", "cerulean", "sea", "ocean"}
    items = robot.objects()

    def words(o):
        return set(o.description.lower().replace("-", " ").split())

    bowls = [o for o in items if "bowl" in words(o) and "yellow" in words(o)]
    if not bowls:
        return
    target = bowls[0]

    picks = [o for o in items
             if "block" in words(o) and words(o) & ocean_words]
    picks.sort(key=lambda o: math.hypot(o.pos[0] - target.pos[0], o.pos[1] - target.pos[1]))

    for blk in picks:
        for attempt in range(3):
            try:
                robot.grasp(blk)
                robot.place_on(target)
                break
            except Exception:
                continue
