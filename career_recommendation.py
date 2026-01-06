def recommend_careers(gpa, grades, careers):
    gpa_threshold = 2.0
    min_score = 60
    recommendations = []

    # if–else condition
    if gpa < gpa_threshold:
        return ["GPA below threshold. Recommendations are limited."]

    # loop through careers
    for career in careers:
        score = 0

        # calculate score using grades
        for course, weight in career["weights"].items():
            if course in grades:
                score += grades[course] * weight
            else:
                score += 50 * weight

        score += gpa * 10

        # if–else inside loop
        if score >= min_score:
            recommendations.append((career["name"], score))

    recommendations.sort(key=lambda x: x[1], reverse=True)
    return recommendations[:3]
