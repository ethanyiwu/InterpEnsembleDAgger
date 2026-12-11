def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    plate = next(o for o in objs if o.category == "plate")
    cabs = [f for f in robot.fixtures() if f.category == "cabinet"]
    if cabs:
        cab = cabs[0]
        # The cabinet's opening is assumed to face the workspace (centroid of the objects)
        cx = sum(o.pos[0] for o in objs) / len(objs)
        cy = sum(o.pos[1] for o in objs) / len(objs)
        dx, dy = cx - cab.pos[0], cy - cab.pos[1]
        n = math.hypot(dx, dy) or 1.0
        reach = max(cab.size[0], cab.size[1]) / 2 + 0.1
        fx, fy = cab.pos[0] + dx / n * reach, cab.pos[1] + dy / n * reach
        bowl = min(bowls, key=lambda b: math.hypot(b.pos[0] - fx, b.pos[1] - fy))
    else:
        gx, gy, _ = robot.gripper_pos()
        bowl = min(bowls, key=lambda b: math.hypot(b.pos[0] - gx, b.pos[1] - gy))
    robot.grasp(bowl)
    robot.place_on(plate)
