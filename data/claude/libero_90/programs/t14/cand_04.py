def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    plate = next(o for o in objs if o.category == "plate")

    # Pick the axis along which the bowls are most spread out, then take the median bowl.
    def spread(i):
        vals = [b.pos[i] for b in bowls]
        return max(vals) - min(vals)
    axis = 0 if spread(0) >= spread(1) else 1
    bowls.sort(key=lambda b: b.pos[axis])
    middle = bowls[len(bowls) // 2]

    robot.grasp(middle)
    robot.place_on(plate)
