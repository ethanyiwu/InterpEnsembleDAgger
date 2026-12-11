def program(robot):
    objs = robot.objects()
    plates = sorted([o for o in objs if o.category == "plate"], key=lambda o: o.pos[1])
    right_plate, left_plate = plates[0], plates[-1]

    def find_mug(desc):
        mugs = [o for o in objs if o.category == "mug"]
        exact = [o for o in mugs if o.description.strip().lower() == desc]
        return exact[0] if exact else [o for o in mugs if desc in o.description.lower()][0]

    white = find_mug("white mug")
    yellow_white = find_mug("yellow and white mug")

    for mug, plate in ((white, left_plate), (yellow_white, right_plate)):
        robot.grasp(mug)
        robot.place_on(plate)
