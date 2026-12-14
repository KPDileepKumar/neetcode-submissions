from typing import List, Tuple


def best_student(scores: List[Tuple[str, int]]) -> str:
    max_score=0
    for student,score in scores:
        if score>max_score:
            top_student=student
            max_score=score
    return top_student



# do not modify below this line
print(best_student([("Alice", 90), ("Bob", 80), ("Charlie", 70)]))
print(best_student([("Alice", 90), ("Bob", 80), ("Charlie", 100)]))
print(best_student([("Alice", 90), ("Bob", 100), ("Charlie", 70)]))
print(best_student([("Alice", 90), ("Bob", 90), ("Charlie", 80), ("David", 100)]))
