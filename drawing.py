import random
# import matplotlib
# import numpy
from matplotlib import pyplot as plt

print("This script aims to showcast the average delay of datagram during networking transport by graph")
print("which is a function of nL/R grows from 0 to infty like a tangent or reverse format")
print("we suppose that R = 100L and n is a params sothat trans time is fixed 10ms, and delay just depends on n")
# timeLengths = [1, 10, 100, 500]
# timeLengths = 10
timeLengths = [1, 4, 16, 64, 256]
L = 10
n_s = [1, 5, 10, 50, 90, 95, 99]
# timeMS = [elem * 1000 for elem in timeLengths]
def simulDelay(during: int, nums: int)->float:
    arrivals = []
    for i in range(nums):
        arrivals.append(random.randint(0, during))
    # print(f"{nums} 10ms transport in {during}")
    arrivals.sort()
    sum = 0
    ends = []
    infty = during + 114514
    while (len(arrivals) > 0 or len(ends) > 0):
        topa = arrivals[0] if len(arrivals) > 0 else infty
        tope = ends[0] if len(ends) > 0 else infty
        t = min(topa, tope)
        if t == tope:
            while len(ends) > 0 and ends[0] == t:
                ends.pop(0)
        if t == topa:
            ts = ends[-1] if len(ends) > 0 else t
            while len(arrivals) > 0 and arrivals[0] == t:
                # print(f"t{t} waiting until start{ts}")
                arrivals.pop(0)
                sum += ts - t
                ends.append(ts + 10)
                ts += 10
    return sum / nums

# text format
# for intensity in n_s:
#     print("for intensity",intensity, "%:")
#     for timeLength in timeLengths:
#         ...
#         print(f"as time = {timeLength}s, average delay is {avgDelay}ms")
plt.title("average delay in different intensity and time length") # density and intensity
plt.xlabel("intensity (nL/R)/%")
plt.ylabel("average delay/ms")
random.seed(114514)
colors = ['b', 'c', 'g', 'y', 'r']
nowColorId = 0
for timeLength in timeLengths:
    x=[]
    y=[]
    for intensity in n_s:
        during = 1000 * timeLength
        nums = intensity * timeLength
        if timeLength <= 16:
            cycles = 10
        else:
            cycles = 1
        sum = 0
        for c in range(cycles):
            sum += simulDelay(during, nums)
        avgDelay = sum / cycles
        x.append(intensity)
        y.append(avgDelay)
    plt.plot(x, y, c = colors[nowColorId], label = f"time length {timeLength}s")
    nowColorId += 1
plt.legend()
plt.show()