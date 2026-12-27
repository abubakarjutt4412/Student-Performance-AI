
def triangular_membership(x, a, b, c):
    """Calculate membership degree using a triangular function."""

    if a == b and x <= b:
        return 1.0

    if b == c and x >= b:
        return 1.0

    if x <= a or x >= c:
        return 0.0

    if x == b:
        return 1.0

    if x < b:
        return (x - a) / (b - a)

    return (c - x) / (c - b)


def calculate_memberships(marks):

    low = triangular_membership(marks, 0, 0, 50)

    medium = triangular_membership(marks, 25, 50, 75)

    high = triangular_membership(marks, 50, 100, 100)

    return {
        "Low": low,
        "Medium": medium,
        "High": high
    }


def classify_performance(predicted_marks):

    memberships = calculate_memberships(predicted_marks)

    # Basic fuzzy rules
    if memberships["Low"] >= memberships["Medium"] and memberships["Low"] >= memberships["High"]:
        performance = "Poor"
        advice = "Improve study habits and practice more."

    elif memberships["Medium"] >= memberships["High"]:
        performance = "Average"
        advice = "Increase study hours and complete assignments."

    else:
        performance = "Excellent"
        advice = "Maintain your good academic performance."

    return performance, advice
