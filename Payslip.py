# Payslip with basic information such as employee details, ppsn, gross salary, PRSI/USC/PAYE calculation. Using conditionals.


name = input('Enter you full name: ')
ppsn = input('Enter your PPSN: ')
frequency = input('Inform the frenquecy of payment (Monthly/Fortnightly/Weekly):')
salary = float(input('Salary/Wages:'))

# PRSI EE is 4.2% of the gross salary, Weekly earnings of €352 or less remain exempt for employees. 

prsi_employee = salary * 0.042
if salary <= 352:
    print('PRSI exempted.')
else:
    print(f'PRSI EE:{prsi_employee}')



# USC is rated as progressive, the salary is rated as below:
# 0.5%: On income from €0 to €12,012 (weekly = €231/ Fortnightly = €462/ Monthly = €1001)
# 2%: On income from €12,012.01 to €28,700 (weekly = €320.92/ Fortnightly = €641.85/ Monthly = €1390.66)
# 3%: On income from €28,700.01 to €70,044 (weekly = €795.07/ Fortnightly = €1590.15/ Monthly = €3445.33)
# 8%: On income from €70,044.01 and over 
# Exemption: No USC applies if total income is €13,000 or less 

usc = 0


