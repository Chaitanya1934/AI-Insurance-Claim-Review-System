def normalize_object_part(part, claim_object):

    part = str(part).lower()

    if claim_object == "car":

        if "rear bumper" in part:
            return "rear_bumper"

        if "front bumper" in part:
            return "front_bumper"

        if "door" in part:
            return "door"

        if "hood" in part:
            return "hood"

        if "windshield" in part:
            return "windshield"

        if "mirror" in part:
            return "side_mirror"

        if "headlight" in part:
            return "headlight"

        if "taillight" in part:
            return "taillight"

        if "fender" in part:
            return "fender"

        if "quarter" in part:
            return "quarter_panel"

        # NEW RULES
        if "trunk" in part:
            return "rear_bumper"

        if "boot" in part:
            return "rear_bumper"

        if "rear of car" in part:
            return "rear_bumper"

        if "rear" in part:
            return "rear_bumper"

        return "body"

    elif claim_object == "laptop":

        if "screen" in part:
            return "screen"

        if "keyboard" in part:
            return "keyboard"

        if "trackpad" in part:
            return "trackpad"

        if "hinge" in part:
            return "hinge"

        if "lid" in part:
            return "lid"

        if "corner" in part:
            return "corner"

        if "port" in part:
            return "port"

        if "base" in part:
            return "base"

        return "body"

    elif claim_object == "package":

        if "corner" in part:
            return "package_corner"

        if "side" in part:
            return "package_side"

        if "seal" in part:
            return "seal"

        if "label" in part:
            return "label"

        if "content" in part:
            return "contents"

        if "item" in part:
            return "item"

        return "box"

    return "unknown"