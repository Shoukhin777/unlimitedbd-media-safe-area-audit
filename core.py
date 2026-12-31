from decimal import Decimal


def number(value, name, positive=False, signed=False):
    """Read a JSON number exactly as written, so 0.1 + 0.2 is 0.3."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a number")
    value = Decimal(str(value))
    if not value.is_finite() or abs(value) > 10**12:
        raise ValueError(f"{name} is out of range")
    if positive and value <= 0:
        raise ValueError(f"{name} must be more than 0")
    if value < 0 and not signed:
        raise ValueError(f"{name} must not be negative")
    return value


def plain(value, digits=6):
    value = round(value, digits)
    return int(value) if value == int(value) else float(value)


def fields(data, required, optional=()):
    if not isinstance(data, dict):
        raise ValueError("the file must hold a JSON object")
    missing, extra = set(required) - set(data), set(data) - set(required) - set(optional)
    if missing:
        raise ValueError("missing: " + ", ".join(sorted(missing)))
    if extra:
        raise ValueError("unknown: " + ", ".join(sorted(map(str, extra))))


def evaluate(data):
    """Boxes are [x, y, width, height] in pixels, measured from the top left."""
    fields(data, ["width", "height", "boxes"], ["margins"])
    size = {"x": number(data["width"], "width", positive=True), "y": number(data["height"], "height", positive=True)}
    margins = data.get("margins", {})
    fields(margins, [], ["left", "right", "top", "bottom"])
    edge = {side: number(margins.get(side, 0), f"{side} margin") for side in ("left", "right", "top", "bottom")}
    safe = {"left": edge["left"], "top": edge["top"], "right": size["x"] - edge["right"], "bottom": size["y"] - edge["bottom"]}
    if safe["left"] >= safe["right"] or safe["top"] >= safe["bottom"]:
        raise ValueError("the margins leave no safe area")
    if not isinstance(data["boxes"], dict) or len(data["boxes"]) > 10000:
        raise ValueError("boxes must be an object with at most 10000 boxes")
    found = []
    for name, box in sorted(data["boxes"].items()):
        if not isinstance(box, list) or len(box) != 4:
            raise ValueError(f"box {name!r} needs [x, y, width, height]")
        x, y = (number(v, f"position of {name!r}", signed=True) for v in box[:2])
        w, h = (number(v, f"size of {name!r}", positive=True) for v in box[2:])
        over = {"left": safe["left"] - x, "right": x + w - safe["right"], "top": safe["top"] - y, "bottom": y + h - safe["bottom"]}
        over = {side: plain(v) for side, v in over.items() if v > 0}
        if over:
            found.append({"name": name, "over_by": over, "fits_if_moved": w <= safe["right"] - safe["left"] and h <= safe["bottom"] - safe["top"]})
    return {"passed": not found, "checked": len(data["boxes"]), "outside": found}
