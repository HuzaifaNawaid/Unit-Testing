def calculate_grade(marks):
    if not 0 <= marks <= 100:
        raise ValueError('Marks must be between 0 and 100')
    for limit, grade in [(80,'A'),(70,'B'),(60,'C'),(50,'D')]:
        if marks >= limit:
            return grade
    return 'F'

if __name__ == '__main__':
    print('Grade:', calculate_grade(int(input('Enter student marks: '))))
