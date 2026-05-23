BASE_HOURS=40
OT_MULTIPLER=1.5
hours=float(input('Enter the number of hours worked: '))
pay_rate=float(input('Enter the hourly pay rate:'))
if hours>BASE_HOURS:
    overtimehours=BASE_HOURS
    overtimepay=float(overtimehours*pay_rate*OT_MULTIPLER)
    grosspay=hours*pay_rate
    print(f'The grosspay is ${grosspay:,.2f}.')
