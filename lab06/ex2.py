import numpy as np
import matplotlib.pyplot as plt

x=np.random.normal(size=100)
# print(x)
d=np.zeros(100)
d[30:60]=1


fig,axs=plt.subplots(4,2)
# fig.suptitle("Semnale")

for i in range(4):
    axs[i,0].plot(x)
    x=np.convolve(x,x)
    axs[i,1].plot(d)
    d=np.convolve(d,d)

#pt aleator ii da o forma concentrata si mai clara, lungimea creste
#pt dreptungi il dupa o convolutie devine triunghi si dupa este rotunjit, lungimea creste

fig.show()
plt.savefig('lab06/ex2.pdf')
plt.show()