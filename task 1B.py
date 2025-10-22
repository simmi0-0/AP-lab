class Student:
    def __init__(self, name: str):
        if not name.strip():
            raise ValueError("Student name cannot be empty.")
        self.__name = name
        self.__grades = {} 
    def add_grade(self, subject: str, score: float) -> None:
        if not (0 <= score <= 100):
            raise ValueError(f"Score for {subject} must be between 0 and 100. Received: {score}")

        self.__grades[subject.capitalize()] = score
        print(f"Grade added/updated: {self.__name} scored {score} in {subject.capitalize()}.")

    def calculate_average(self) -> float:
        if not self.__grades:
            return 0.0

        total_score = sum(self.__grades.values())
        num_subjects = len(self.__grades)

        return total_score / num_subjects

    def get_info(self) -> None:
        average = self.calculate_average()
        print(f"\n--- Student Information ---")
        print(f"Name: {self.__name}")
        print(f"Current GPA (Average Score): {average:.2f}")
        
        if self.__grades:
            print(f"Detailed Grades:")
            for subject, score in self.__grades.items():
                print(f"  - {subject}: {score}")
        else:
            print("No grades recorded yet.")
        print("---------------------------")


student1 = Student("Michael Scott")

student1.add_grade("Math", 85.5)
student1.add_grade("History", 92)
student1.add_grade("Science", 78)

student1.get_info()

student1.add_grade("Math", 90)

student1.get_info()

try:
    student1.add_grade("Art", 101)
except ValueError as e:
    print(f"\nGrade addition failed (as expected): {e}")

try:
    student1.add_grade("Music", -5)
except ValueError as e:
    print(f"Grade addition failed (as expected): {e}")