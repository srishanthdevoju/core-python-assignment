def positive_feedback_percentage(ratings):
    if not ratings:
        return "No ratings available!"
    positives = [r for r in ratings if r >= 4]
    percentage = (len(positives) / len(ratings)) * 100
    return round(percentage, 2)

ratings = list(map(int, input("Enter ratings: ").split()))
print("Positive Feedback:", str(positive_feedback_percentage(ratings)) + "%")
