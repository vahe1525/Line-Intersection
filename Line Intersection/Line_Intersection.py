class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

def on_segment(p, q, r):
    """
    Checks if point 'q' lies on line segment 'pr'.
    This function is used only when p, q, and r are collinear.
    """
    if (q.x <= max(p.x, r.x) and q.x >= min(p.x, r.x) and
        q.y <= max(p.y, r.y) and q.y >= min(p.y, r.y)):
        return True
    return False

def orientation(p, q, r):
    # Using the cross product formula to determine orientation
    val = (q.y - p.y) * (r.x - q.x) - (q.x - p.x) * (r.y - q.y)

    if val == 0:
        return 0  # Collinear
    elif val > 0:
        return 1  # Clockwise
    else:
        return 2  # Counterclockwise

def do_intersect(p1, q1, p2, q2):
    # Find the four orientations needed for the general and special cases
    o1 = orientation(p1, q1, p2)
    o2 = orientation(p1, q1, q2)
    o3 = orientation(p2, q2, p1)
    o4 = orientation(p2, q2, q1)

    # Two segments intersect if (p1, q1, p2) and (p1, q1, q2) have different orientations
    # AND (p2, q2, p1) and (p2, q2, q1) have different orientations.
    if (o1 != o2) and (o3 != o4):
        return True

    
    # Case 1: p1, q1 and p2 are collinear and p2 lies on segment p1q1
    if (o1 == 0) and on_segment(p1, p2, q1):
        return True

    # Case 2: p1, q1 and q2 are collinear and q2 lies on segment p1q1
    if (o2 == 0) and on_segment(p1, q2, q1):
        return True

    # Case 3: p2, q2 and p1 are collinear and p1 lies on segment p2q2
    if (o3 == 0) and on_segment(p2, p1, q2):
        return True

    # Case 4: p2, q2 and q1 are collinear and q1 lies on segment p2q2
    if (o4 == 0) and on_segment(p2, q1, q2):
        return True

    # If none of the cases above apply, the segments do not intersect
    return False

p1 = Point(1, 1)
q1 = Point(10, 1)
p2 = Point(1, 2)
q2 = Point(10, 2)
    
if do_intersect(p1, q1, p2, q2):
    print("Example 1: Yes, segments intersect.")
else:
    print("Example 1: No, segments do not intersect.")