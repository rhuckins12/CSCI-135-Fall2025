'''
Riley Huckins
CSCI 135 Fall 2025
Module 1-4
'''

hourly_wage = float(input("Enter your hourly wage: "))
hours_worked = float(input("Enter the number of hours worked: "))

gross_pay = hourly_wage * hours_worked
tax_amount = gross_pay * 0.10
net_pay = gross_pay - tax_amount

print("Hourly Wage:", hourly_wage)
print("Hours Worked:", hours_worked)
print("Gross Pay:", gross_pay)
print("Tax Amount:", tax_amount)
print("Net Pay:", net_pay)
