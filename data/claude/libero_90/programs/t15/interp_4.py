def program(robot):
    bowls = [o for o in robot.objects()
             if o.category == "bowl" and "black" in o.description.lower()]
    def score(b):
        return sum(math.hypot(b.pos[0] - o.pos[0], b.pos[1] - o.pos[1])
                   for o in bowls if o is not b)
    target = min(bowls, key=score)
    cabinet = next(f for f in robot.fixtures() if "cabinet" in f.category.lower()
                   or "cabinet" in f.description.lower())
    robot.grasp(target)
    robot.place_on(cabinet)
