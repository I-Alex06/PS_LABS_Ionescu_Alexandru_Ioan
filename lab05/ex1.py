import numpy as np
import matplotlib.pyplot as plt
import csv
import datetime

file='Train.csv'

x=np.genfromtxt(file, delimiter=',',usecols=(2), skip_header=1, dtype=int)
print(x)
N=len(x)

X2=np.fft.fft(x)
X=abs(X2/N)
X=X[:N//2]
# f = np.array(1/3600 * np.linspace(0, N//2, N//2)/N)
freq=1.0/3600*np.linspace(0, N//2, N//2)/N
# print(freq)
# exit()





#a) 1/ora sau 24/zi
#b) 25-08-2012 00:00   ---  25-09-2014 23:00
with open(file, 'r') as f:
    reader = csv.reader(f)
    next(reader)
    start_date_str = next(reader)[1]
    start_date = datetime.datetime.strptime(start_date_str, '%d-%m-%Y %H:%M')
    for row in reader:
        end_date_str = row[1]
    end_date = datetime.datetime.strptime(end_date_str, '%d-%m-%Y %H:%M')
    time=end_date - start_date
    print(time)
    print(time.seconds /3600 +time.days * 24 +1, 'ore')
    # print(time.days, 'zile')
    print(N)
    
    
#c) 0.5 / ora sau 12/zi
#d)

fig, ax = plt.subplots()

ax.stem(freq, X)
fig.tight_layout()
fig.show()
plt.savefig('d.pdf')
plt.show()


#e)
print(X[0])
#da contine pt ca >0
x=np.genfromtxt(file, delimiter=',',usecols=(2), skip_header=1, dtype=int)
x=x-np.mean(x)

X2=np.fft.fft(x)
X=abs(X2/N)
X=X[:N//2]

print(X[0])
#am eliminat, aproape 0