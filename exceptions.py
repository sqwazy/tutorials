try:
    age=int(input('Age: '))
    income=20000
    risk=income/age
    print(f'Your age is:{age}')
except ValueError:
    print("invalid error")
except ZeroDivisionError:
    print("age cannot be zero")
