def program(robot):
    warm = {"yellow", "orange", "gold", "golden", "amber"}
    objs = robot.objects()

    def words(o):
        return set(o.description.lower().replace("-", " ").split())

    bowls = [o for o in objs if o.category == "bowl" and "blue" in words(o)]
    bowl = bowls[0]
    targets = [o for o in objs
               if o.category == "block" and words(o) & warm]
    targets.sort(key=lambda o: math.dist(o.pos[:2], bowl.pos[:2]))

    for blk in targets:
        attempts = 0
        while attempts < 3:
            attempts += 1
            try:
                robot.grasp(blk)
            except PrimitiveError:
                continue
            robot.place_on(bowl)
            break
