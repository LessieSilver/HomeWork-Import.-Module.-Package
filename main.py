import datetime
from application.salary import calculate_salary
from application.db.people import get_employees

if __name__ == '__main__':
    current_date = datetime.date.today()
    print(f"Текущая дата: {current_date}")

    get_employees()
    calculate_salary()