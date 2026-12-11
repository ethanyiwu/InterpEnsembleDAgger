def program(robot):
    bowls = [o for o in robot.objects()
             if o.category == "bowl" and "black" in o.description.lower()]
    cabinet = next(f for f in robot.fixtures() if f.category == "cabinet")
    center = [sum(b.pos[i] for b in bowls) / len(bowls) for i in range(2)]
    axis = max(range(2), key=lambda i:
               abs(center[i] - cabinet.pos[i]) - cabinet.size[i] / 2)
    direction = 1 if center[axis] >= cabinet.pos[axis] else -1
    plane = cabinet.pos[axis] + direction * cabinet.size[axis] / 2
    bowls.sort(key=lambda b: abs(b.pos[axis] - plane))
    robot.grasp(bowls[len(bowls) // 2])
    robot.place_on(bowls[0])
