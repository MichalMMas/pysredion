days = ['mon','tue','wed','thu','fri','sat','sun']

workdays = days.copy()

#workdays = workdays[:-2]
workdays.remove('sat')
workdays.remove('sun')

print(days)
print(workdays)
