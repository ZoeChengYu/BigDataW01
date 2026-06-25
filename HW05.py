import datetime
start_time=datetime.datetime(2026,2,25)
for week in range(1,19):
    current_week_date = start_time + datetime.timedelta(weeks=week-1)
    date_str = current_week_date.strftime("%Y-%m%d")
    print(f"第{week:02d}週: {date_str}")
