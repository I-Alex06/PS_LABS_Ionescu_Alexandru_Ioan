import numpy as np
import matplotlib.pyplot as plt
B = 2
#reconstuctia devine accurate cand fs>=2B

t=np.linspace(-3,3,10000)
x= np.sinc(B*t)**2
fs =np.array([1,1.5,2,4])
ts = 1/fs
t_esant=[np.arange(np.ceil(-3/ts[i]), np.floor(3/ts[i]) + 1) * ts[i] for i in range(len(fs))]
# print(t_esant[1])
xn =[np.sinc(B* t_esant[i])**2 for i in range(len(fs))]
# print(xn[1])

x_rec=[]
for i in range(len(fs)):
    temp = np.zeros(len(t))
    for j in range(len(t)):
        for k in range(len(t_esant[i])):
            temp[j] += xn[i][k] * np.sinc((t[j]-t_esant[i][k])/ts[i])
    x_rec.append(temp)
x_rec = np.array(x_rec)
# print(x_rec.shape)
# print(x_rec)
fig,axs=plt.subplots(2,2)
for ax, i in zip(axs.flatten(), range(len(fs))):
    ax.plot(t,x,color='k')
    ax.stem(t_esant[i],xn[i],linefmt='tab:orange',basefmt='k')
    ax.plot(t,x_rec[i],color='limegreen',linestyle='--')
    ax.set_title(f"Fs={fs[i]}Hz")
    ax.set_xlabel("t[s]")
    ax.set_ylabel("Amplitude")

fig.tight_layout()
fig.show()
plt.savefig('lab06/ex1B2.pdf')
plt.show()