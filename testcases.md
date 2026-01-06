# Test Case – AI Career Recommendation (FR1)

## TC-01: GPA Below Threshold (Limited Recommendation)

- **Requirement ID:** FR1  
- **Related Algorithm Path:** Path 1 (GPA < 2.0 = Yes)

### Preconditions / Conditions
- The system is running and career paths are configured.
- The student input form is available.
- GPA threshold is set to **2.0**.

### Test Data (Input)
- GPA = **1.8**
- Grades:
  - Math = 90
  - Programming = 80
  - Control = 85
- Careers list = (at least 3 careers available)

### Steps
1. Enter the student GPA and course grades.
2. Run the career recommendation process.
3. Observe the output shown to the user.

### Expected Result
- The system displays a warning message: **"GPA is below threshold. Recommendations are limited."**
- The system returns a **limited recommendation** (e.g., "Academic Support Plan / Improve GPA first").
- The system does **not** proceed to the career scoring loop.

### Relevance
This test case validates the correct handling of the **low GPA condition** in the algorithm. It ensures that the system does not provide misleading career recommendations when the student does not meet the minimum academic threshold, which supports correctness and reliability of FR1.
