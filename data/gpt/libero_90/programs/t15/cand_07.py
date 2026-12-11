def program(robot):
    bowls = [o for o in robot.objects()
             if o.category == "bowl" and "black" in o.description.lower()]
    middle = min(bowls, key=lambda b: sum(
        abs(b.pos[1] - other.pos[1]) for other in bowls))
    cabinet = next(f for f in robot.fixtures() if f.category == "cabinet")
    robot.grasp(middle)
    robot.place_on(cabinet)
