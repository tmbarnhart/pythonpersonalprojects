from datetime import date
from pathlib import Path

# 2026-01-27 format
today = date.today().isoformat() 

log_dir = Path('logs')
log_dir.mkdir(exist_ok=True)

filename = log_dir / f'{today}.txt'

# inputs for database
systems = input('Systems worked with today: ')
issues = input('What did you struggle with today?: ')
improvement = input('What did you improve on today?: ')
knowledge = input('What did you learn today?: ')
leadership = input('Who did you help today?: ')
timetoday = input('How much time did you work today?: ')

# write into file
with open(filename, 'w', encoding='utf-8') as f:
    f.write(f'DATE: {today}\n')
    f.write(f'SYSTEMS: {systems}\n')
    f.write(f'ISSUES: {issues}\n')
    f.write(f'IMPROVEMENT: {improvement}\n')
    f.write(f'KNOWLEDGE: {knowledge}\n')
    f.write(f'LEADERSHIP: {leadership}\n')
    f.write(f'TIMETODAY: {timetoday}\n')
    
print("Saved:", filename)