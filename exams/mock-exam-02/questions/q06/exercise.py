# Question 6. Language course lessons.
# Write the Lesson constructor, Course.minutes_for_level, and print_busiest_campus.
# Keep the class names and the attribute names.
# Remove raise NotImplementedError when you write each part.


class Lesson:
    def __init__(self, student, minutes, level):
        raise NotImplementedError


class Course:
    def __init__(self, course_id, campus):
        self.course_id = course_id
        self.campus = campus
        self.lessons = []

    def minutes_for_level(self, level):
        raise NotImplementedError


def print_busiest_campus(courses, level):
    raise NotImplementedError


def main():
    course = Course(1, "west")
    course.lessons = [Lesson("Dana", 45, "A"), Lesson("Noam", 30, "B")]
    print(course.minutes_for_level("A"))
    print_busiest_campus([course], "A")


if __name__ == "__main__":
    main()
