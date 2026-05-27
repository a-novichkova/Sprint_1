time_line = '1h 45m,360s,25m,30m 120s,2h 60s'

total_minutes = 0

for i in time_line.split(','):
    units = i.split()
    for unit in units:
        if 'h' in unit:
            hours = unit.replace('h', '')
            total_minutes += int(hours) * 60
        elif 'm' in unit:
            minutes = unit.replace('m', '')
            total_minutes += int(minutes)
        elif 's' in unit:
            seconds = unit.replace('s', '')
            total_minutes += int(seconds) // 60

print(total_minutes)