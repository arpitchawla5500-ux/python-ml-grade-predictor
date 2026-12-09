def train_linear_regression(hours, scores):
    n = len(hours)
    mean_x = sum(hours) / n
    mean_y = sum(scores) / n

    numerator = sum((hours[i] - mean_x) * (scores[i] - mean_y) for i in range(n))
    denominator = sum((hours[i] - mean_x) ** 2 for i in range(n))

    slope = numerator / denominator
    intercept = mean_y - slope * mean_x
    return slope, intercept

def predict_score(study_hours, slope, intercept):
    return round(slope * study_hours + intercept, 2)

if __name__ == "__main__":
    study_hours = [1, 2, 3, 4, 5, 6, 7, 8]
    exam_scores = [42, 50, 56, 65, 72, 78, 86, 93]

    m, b = train_linear_regression(study_hours, exam_scores)
    target_hours = 6.5
    predicted = predict_score(target_hours, m, b)
    print(f"Predicted exam score for {target_hours} study hours: {predicted}%")
