# Career Recommendation Algorithm (FR1)

## Purpose
The purpose of this algorithm is to recommend suitable career paths for MEC students based on their academic performance. The algorithm evaluates the student’s GPA and key course grades to generate appropriate career recommendations.

---

## Algorithm (Pseudocode)

1. Set gpaThreshold = 2.0
2. Set minScore = 60
3. Create empty list recommendations

4. IF GPA < gpaThreshold THEN
5.     Display warning: "GPA is below threshold. Recommendations are limited."
6.     RETURN ["Academic Support Plan / Improve GPA first"]
   ELSE
7.     FOR each career in careers DO
8.         score = 0
9.         FOR each required course DO
10.            IF grade exists THEN
11.                score = score + weighted grade
               ELSE
12.                score = score + default grade
13.            ENDIF
14.         ENDFOR
15.         score = score + GPA contribution
16.         IF score >= minScore THEN
17.            Add career to recommendations
18.         ENDIF
19.     ENDFOR
20. ENDIF

21. RETURN top recommended careers
