def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description.lower()]
    bowls.sort(key=lambda o: o.pos[0])
    target = bowls[len(bowls) // 2]
    cabinet = next(f for f in robot.fixtures() if "cabinet" in f.category.lower() or "cabinet" in f.description.lower())
    robot.grasp(target)
    robot.place_on(cabinet)
