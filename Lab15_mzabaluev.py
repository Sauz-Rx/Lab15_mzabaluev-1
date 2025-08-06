from pathlib import Path
import csv 
import matplotlib.pyplot as plt
from datetime import datetime 

path = Path('OHUR.csv')
lines = path.read_text(encoding='utf-8').splitlines()

reader = csv.reader(lines)
header_row = next(reader)

#for index,  col_title in enumerate(header_row):
#    print(f'{index} {col_title}', end=' ')
#print() 

#Processing the info from the file
dates = []
ohur = []

for row in reader:
    try:
        date = datetime.strptime(row[0], '%Y-%m-%d') 
        rate = float(row[1])
        dates.append(date)
        ohur.append(rate)
    except ValueError:
        continue


#Graphing the prosssed data 
plt.plot(dates, ohur, color='red')
plt.title('(OHUR) Ohio unemployment rate from 1976 to 2022')
plt.xlabel('Date')
plt.ylabel('unemployemnt rate (percentage)')
plt.grid(True)
plt.show()
