import numpy as np

N = 10

p=np.random.normal(size=N+1)
q=np.random.normal(size=N+1)
# print(p)
# print(q)
while p[-1] == 0:
    p[-1] = np.random.normal()
while q[-1] == 0:
    q[-1] = np.random.normal()
# exit(0)

r_poly = np.zeros(N*2+1)
for i in range(N+1):
    for j in range(N+1):
        r_poly[i+j] +=p[i]*q[j]

r_poly2 = np.polymul(p, q)
# print(r_poly)
# print(r_poly2)
# exit(0)
l=2*N+1
p_fft = np.fft.rfft(p, n=l)
q_fft = np.fft.rfft(q, n=l)
r_fft = np.fft.irfft(p_fft * q_fft, n=l)
# print(r_fft)

print(r_poly)
print(r_poly2)
print(r_fft)

print(np.allclose(r_poly, r_poly2))
print(np.allclose(r_poly, r_fft))
