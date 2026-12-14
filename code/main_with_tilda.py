from pathlib import Path
from math import exp

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from with_tilda1 import terrigen


p_well1 = 5e+6
p_well2 = 7.5e+6
p_well3 = 10e+6
# cW_well = 0.85
# cA_well = 0.15

res1 = terrigen(p_well1)
L = res1[0]
h = res1[1]
N = res1[2]
tMax = res1[3]
tau = res1[4]
Time = res1[5]

p1 = res1[6]
a1 = res1[7]
cA1 = res1[8]
cS1 = res1[9]
cHS1 = res1[10]
cW1 = res1[11]
sW1 = res1[12]
sO1 = res1[13]
JA1 = res1[14]
JS1 = res1[15]
JHS1 = res1[16]
JW_komp1 = res1[17]
JW1 = res1[18]
JM1 = res1[19]
xf1 = res1[20]
roW1 = res1[21]
roO1 = res1[22]
m1 = res1[23]
vW1 = res1[24]
vO1 = res1[25]
K1 = res1[26]
kW1 = res1[27]
kO1 = res1[28]
myuW1 = res1[29]

p0 = res1[30]
m0 = res1[31]
K0 = res1[32]
a0 = res1[33]
sW0 = res1[34]

xf1 = res1[35]


res2 = terrigen(p_well2)

p2 = res2[6]
a2 = res2[7]
cA2 = res2[8]
cS2 = res2[9]
cHS2 = res2[10]
cW2 = res2[11]
sW2 = res2[12]
sO2 = res2[13]
JA2 = res2[14]
JS2 = res2[15]
JHS2 = res2[16]
JW_komp2 = res2[17]
JW2 = res2[18]
JM2 = res2[19]
xf2 = res2[20]
roW2 = res2[21]
roO2 = res2[22]
m2 = res2[23]
vW2 = res2[24]
vO2 = res2[25]
K2 = res2[26]
kW2 = res2[27]
kO2 = res2[28]
myuW2 = res2[29]

xf2 = res2[35]

res3 = terrigen(p_well3)

p3 = res3[6]
a3 = res3[7]
cA3 = res3[8]
cS3 = res3[9]
cHS3 = res3[10]
cW3 = res3[11]
sW3 = res3[12]
sO3 = res3[13]
JA3 = res3[14]
JS3 = res3[15]
JHS3 = res3[16]
JW_komp3 = res3[17]
JW3 = res3[18]
JM3 = res3[19]
xf3 = res3[20]
roW3 = res3[21]
roO3 = res3[22]
m3 = res3[23]
vW3 = res3[24]
vO3 = res3[25]
K3 = res3[26]
kW3 = res3[27]
kO3 = res3[28]
myuW3 = res3[29]

xf3 = res3[35]


# Результаты

x = [i * h for i in range(N + 1)]

# import locale
#
# # Set to users preferred locale:
# try:
#     locale.setlocale(locale.LC_NUMERIC, "de_DE")
# except locale.Error:
#     pass
# # Or a specific locale:
# plt.rcdefaults()
# plt.rcParams['axes.formatter.use_locale'] = True
# mpl.rcParams['axes.formatter.useoffset'] = False

fig = plt.figure(figsize=(12, 8))
# plt.style.use('classic')

mpl.rcParams['font.size'] = 20
# mpl.rc('font',family='Times New Roman')
# plt.rc('text', usetex=True)
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
plt.rcParams['mathtext.fontset'] = 'stix'

# plt.subplot(2,2,1)
ax = fig.add_axes([0.1, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = p_well1 / (1e+5)
var_name_min = p0 / (1e+5)
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)

ax.plot(x[0:N//10], p1[Time // 30, 0:N//10] / 10 ** 5, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], p1[Time // 6, 0:N//10] / 10 ** 5, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], p1[Time // 3, 0:N//10] / 10 ** 5, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], p1[Time - 1, 0:N//10] / 10 ** 5, ls=':', color="k", linewidth=2)
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$p$, $10^5$ Pa', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=5\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(a)$', fontstyle='italic', fontsize=20)
# plt.title('a)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, 20, 'x, m', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
# plt.yticks(y_ticks)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')

# plt.subplot(2,2,2)
ax = fig.add_axes([0.61, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = p_well2 / (1e+5)
var_name_min = p0 / (1e+5)
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)

ax.plot(x[0:N//10], p2[Time // 30, 0:N//10] / 10 ** 5, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], p2[Time // 6, 0:N//10] / 10 ** 5, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], p2[Time // 3, 0:N//10] / 10 ** 5, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], p2[Time - 1, 0:N//10] / 10 ** 5, ls=':', color="k", linewidth=2)

# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('b)', loc='center', fontstyle='italic', fontname='Times New Roman')

# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$p$, $10^5$ Pa', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=3\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(3.05, 20, 'x, m', fontstyle='italic', fontsize=20)
plt.text(1.5, abc_place, r'$(b)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

# plt.subplot(2,2,3)
ax = fig.add_axes([0.35, 0.15, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = p_well3 / (1e+5)
var_name_min = p0 / (1e+5)
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], p3[Time // 30, 0:N//10] / 10**5, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], p3[Time//6, 0:N//10] / 10**5, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], p3[Time//3, 0:N//10] / 10**5, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], p3[Time - 1, 0:N//10] / 10**5, ls=':', color="k", linewidth=2)
# plt.legend(['t=0', 't=5', 't=15', 't=30'])
# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('c)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)

# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$p$, $10^5$ Pa', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(3.05, 20, 'x, m', fontstyle='italic', fontsize=20)
plt.text(1.5, abc_place, r'$(c)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

labels = ['$t$ = $1$ $day$', '$t$ = $5$ $days$', '$t$ = $10$ $days$', '$t$ = $1$ $month$']

plt.figlegend(ncol=5, labels=labels, loc='lower center', fontsize=20, frameon=False)

plt.subplots_adjust(left=0.12, bottom=0.1, right=0.85, top=0.96, wspace=0.4, hspace=0.4)
Path("with_tilda1").mkdir(exist_ok=True)
plt.savefig("with_tilda1/Pressures.png", dpi=300)
plt.close()



fig = plt.figure(figsize=(12, 8))
# plt.style.use('classic')

mpl.rcParams['font.size'] = 20
# mpl.rc('font',family='Times New Roman')
# plt.rc('text', usetex=True)
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
plt.rcParams['mathtext.fontset'] = 'stix'

# plt.subplot(2,2,1)
ax = fig.add_axes([0.1, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(h, 3)
var_name_max = max(max(vW1[Time//30,1:N//10]), max(vW1[Time//6,1:N//10]), max(vW1[Time//3,1:N//10]), max(vW1[Time-1,1:N//10]))*1e7
var_name_min = 0
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[1:N//10], vW1[Time // 30, 1:N//10] * 1e7, ls='-', color="k", linewidth=2)
ax.plot(x[1:N//10], vW1[Time // 6, 1:N//10] * 1e7, ls='--', color="k", linewidth=2)
ax.plot(x[1:N//10], vW1[Time // 3, 1:N//10] * 1e7, ls='-.', color="k", linewidth=2)
ax.plot(x[1:N//10], vW1[Time - 1, 1:N//10] * 1e7, ls=':', color="k", linewidth=2)
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$v_W$, $10^{-7}$ $m/s$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=5\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(a)$', fontstyle='italic', fontsize=20)
# plt.title('a)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, 0, 'x, m', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([h, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')

# plt.subplot(2,2,2)
ax = fig.add_axes([0.61, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(h, 3)
var_name_max = max(max(vW2[Time//30,1:N//10]), max(vW2[Time//6,1:N//10]), max(vW2[Time//3,1:N//10]), max(vW2[Time-1,1:N//10]))*1e7
var_name_min = 0
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[1:N//10], vW2[Time // 30, 1:N//10] * 1e7, ls='-', color="k", linewidth=2)
ax.plot(x[1:N//10], vW2[Time // 6, 1:N//10] * 1e7, ls='--', color="k", linewidth=2)
ax.plot(x[1:N//10], vW2[Time // 3, 1:N//10] * 1e7, ls='-.', color="k", linewidth=2)
ax.plot(x[1:N//10], vW2[Time - 1, 1:N//10] * 1e7, ls=':', color="k", linewidth=2)

# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('b)', loc='center', fontstyle='italic', fontname='Times New Roman')

# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$v_W$, $10^{-7}$ $m/s$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=3\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(3.05, 0, 'x, m', fontstyle='italic', fontsize=20)
plt.text(1.5, abc_place, r'$(b)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([h, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

# plt.subplot(2,2,3)
ax = fig.add_axes([0.35, 0.15, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(h, 3)
var_name_max = max(max(vW3[Time//30,1:N//10]), max(vW3[Time//6,1:N//10]), max(vW3[Time//3,1:N//10]), max(vW3[Time-1,1:N//10]))*1e7
var_name_min = 0
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[1:N//10], vW3[Time // 30, 1:N//10] * 1e7, ls='-', color="k", linewidth=2)
ax.plot(x[1:N//10], vW3[Time // 6, 1:N//10] * 1e7, ls='--', color="k", linewidth=2)
ax.plot(x[1:N//10], vW3[Time // 3, 1:N//10] * 1e7, ls='-.', color="k", linewidth=2)
ax.plot(x[1:N//10], vW3[Time - 1, 1:N//10] * 1e7, ls=':', color="k", linewidth=2)
# plt.legend(['t=0', 't=5', 't=15', 't=30'])
# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('c)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)

# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$v_W$, $10^{-7}$ $m/s$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(3.05, 0, 'x, m', fontstyle='italic', fontsize=20)
plt.text(1.5, abc_place, r'$(c)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([h, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

labels = ['$t$ = $1$ $day$', '$t$ = $5$ $days$', '$t$ = $10$ $days$', '$t$ = $1$ $month$']

plt.figlegend(ncol=5, labels=labels, loc='lower center', fontsize=20, frameon=False)

plt.subplots_adjust(left=0.12, bottom=0.1, right=0.85, top=0.96, wspace=0.4, hspace=0.4)
Path("with_tilda1").mkdir(exist_ok=True)
plt.savefig("with_tilda1/velocity.png", dpi=300)
plt.close()



fig = plt.figure(figsize=(12, 8))
# plt.style.use('classic')

mpl.rcParams['font.size'] = 20
# mpl.rc('font',family='Times New Roman')
# plt.rc('text', usetex=True)
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
plt.rcParams['mathtext.fontset'] = 'stix'

# plt.subplot(2,2,1)
ax = fig.add_axes([0.1, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(cA1[Time//30, :]), max(cA1[Time // 6, :]), max(cA1[Time // 3, :]), max(cA1[Time-1, :]))
var_name_min = 0
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], cA1[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], cA1[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], cA1[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], cA1[Time-1, 0:N//10], ls=':', color="k", linewidth=2)
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$c_A$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=5\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(a)$', fontstyle='italic', fontsize=20)
# plt.title('a)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, 0, 'x, m', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')

# plt.subplot(2,2,2)
ax = fig.add_axes([0.61, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(cA2[Time//30, :]), max(cA2[Time // 6, :]), max(cA2[Time // 3, :]), max(cA2[Time-1, :]))
var_name_min = 0
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], cA2[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], cA2[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], cA2[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], cA2[Time-1, 0:N//10], ls=':', color="k", linewidth=2)

ax.ticklabel_format(style='plain', useOffset=True, axis='y')

# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('b)', loc='center', fontstyle='italic', fontname='Times New Roman')

# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$c_A$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=3\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(3.05, 0, 'x, m', fontstyle='italic', fontsize=20)
plt.text(1.5, abc_place, r'$(b)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)

# plt.subplot(2,2,3)
ax = fig.add_axes([0.35, 0.15, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(cA3[Time//30, :]), max(cA3[Time // 6, :]), max(cA3[Time // 3, :]), max(cA3[Time-1, :]))
var_name_min = 0
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], cA3[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], cA3[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], cA3[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], cA3[Time-1, 0:N//10], ls=':', color="k", linewidth=2)
# plt.legend(['t=0', 't=5', 't=15', 't=30'])
# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('c)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, 0, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$c_A$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(c)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)

labels = ['$t$ = $1$ $day$', '$t$ = $5$ $days$', '$t$ = $10$ $days$', '$t$ = $1$ $month$']

plt.figlegend(ncol=5, labels=labels, loc='lower center', fontsize=20, frameon=False)

plt.subplots_adjust(left=0.12, bottom=0.1, right=0.85, top=0.96, wspace=0.4, hspace=0.4)
Path("with_tilda1").mkdir(exist_ok=True)
plt.savefig("with_tilda1/cA.png", dpi=300)
plt.close()



fig = plt.figure(figsize=(12, 8))
# plt.style.use('classic')

mpl.rcParams['font.size'] = 20
# mpl.rc('font',family='Times New Roman')
# plt.rc('text', usetex=True)
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
plt.rcParams['mathtext.fontset'] = 'stix'

# plt.subplot(2,2,1)
ax = fig.add_axes([0.1, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(m1[Time//30, 0:N//10]), max(m1[Time//6, 0:N//10]), max(m1[Time//3, 0:N//10]), max(m1[Time-1, 0:N//10]))
var_name_min = min(min(m1[Time//30, 0:N//10]), min(m1[Time//6, 0:N//10]), min(m1[Time//3, 0:N//10]), min(m1[Time-1, 0:N//10]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)

ax.plot(x[0:N//10], m1[0, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], m1[Time // 12, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], m1[Time // 2, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], m1[Time - 1, 0:N//10], ls=':', color="k", linewidth=2)
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$m$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=5\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(a)$', fontstyle='italic', fontsize=20)
# plt.title('a)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, m0, 'x, m', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')

# plt.subplot(2,2,2)
ax = fig.add_axes([0.61, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(m2[Time//30, 0:N+1]), max(m2[Time//6, 0:N+1]), max(m2[Time//3, 0:N+1]), max(m2[Time-1, 0:N+1]))
var_name_min = min(min(m2[Time//30, 0:N//10]), min(m2[Time//6, 0:N//10]), min(m2[Time//3, 0:N//10]), min(m2[Time-1, 0:N//10]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)

ax.plot(x[0:N//10], m2[0, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], m2[Time // 12, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], m2[Time // 2, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], m2[Time - 1, 0:N//10], ls=':', color="k", linewidth=2)

ax.ticklabel_format(style='plain', useOffset=True, axis='y')

# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('b)', loc='center', fontstyle='italic', fontname='Times New Roman')
plt.text(3.05, m0, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$m$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=3\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(b)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)

# plt.subplot(2,2,3)
ax = fig.add_axes([0.35, 0.15, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(m3[Time//30, 0:N+1]), max(m3[Time//6, 0:N+1]), max(m3[Time//3, 0:N+1]), max(m3[Time-1, 0:N+1]))
var_name_min = min(min(m3[Time//30, 0:N//10]), min(m3[Time//6, 0:N//10]), min(m3[Time//3, 0:N//10]), min(m3[Time-1, 0:N//10]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)

ax.plot(x[0:N//10], m3[0, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], m3[Time // 12, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], m3[Time // 2, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], m3[Time - 1, 0:N//10], ls=':', color="k", linewidth=2)
# plt.legend(['t=0', 't=5', 't=15', 't=30'])
# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('c)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, m0, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$m$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(c)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)

labels = ['$t$ = $1$ $day$', '$t$ = $5$ $days$', '$t$ = $10$ $days$', '$t$ = $1$ $month$']

plt.figlegend(ncol=5, labels=labels, loc='lower center', fontsize=20, frameon=False)

plt.subplots_adjust(left=0.12, bottom=0.1, right=0.85, top=0.96, wspace=0.4, hspace=0.4)
Path("with_tilda1").mkdir(exist_ok=True)
plt.savefig("with_tilda1/porosity.png", dpi=300)
plt.close()



fig = plt.figure(figsize=(12, 8))
# plt.style.use('classic')

mpl.rcParams['font.size'] = 20
# mpl.rc('font',family='Times New Roman')
# plt.rc('text', usetex=True)
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
plt.rcParams['mathtext.fontset'] = 'stix'

# plt.subplot(2,2,1)
ax = fig.add_axes([0.1, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(K1[Time//30, :]), max(K1[Time//6, :]), max(K1[Time//3, :]), max(K1[Time-1, :])) * 10 ** 15
var_name_min = K0 * (1e+15)
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], K1[Time//30, 0:N//10] * 10 ** 15, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], K1[Time//6, 0:N//10] * 10 ** 15, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], K1[Time//3, 0:N//10] * 10 ** 15, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], K1[Time - 1, 0:N//10] * 10 ** 15, ls=':', color="k", linewidth=2)
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, 'K, $m^2$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=5\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(a)$', fontstyle='italic', fontsize=20)
# plt.title('a)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, K0*10**15, 'x, m', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')

# plt.subplot(2,2,2)
ax = fig.add_axes([0.61, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(K2[Time//30, :]), max(K2[Time//6, :]), max(K2[Time//3, :]), max(K2[Time-1, :])) * 10 ** 15
var_name_min = K0 * (1e+15)
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], K2[Time//30, 0:N//10] * 10 ** 15, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], K2[Time//6, 0:N//10] * 10 ** 15, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], K2[Time//3, 0:N//10] * 10 ** 15, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], K2[Time - 1, 0:N//10] * 10 ** 15, ls=':', color="k", linewidth=2)

ax.ticklabel_format(style='plain', useOffset=True, axis='y')

# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('b)', loc='center', fontstyle='italic', fontname='Times New Roman')
plt.text(3.05, K0*10**15, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, 'K, $m^2$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=3\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(b)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

# plt.subplot(2,2,3)
ax = fig.add_axes([0.35, 0.15, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(K3[Time//30, :]), max(K3[Time//6, :]), max(K3[Time//3, :]), max(K3[Time-1, :])) * 10 ** 15
var_name_min = K0 * (1e+15)
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], K3[Time//30, 0:N//10] * 10 ** 15, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], K3[Time//6, 0:N//10] * 10 ** 15, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], K3[Time//3, 0:N//10] * 10 ** 15, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], K3[Time - 1, 0:N//10] * 10 ** 15, ls=':', color="k", linewidth=2)
# plt.legend(['t=0', 't=5', 't=15', 't=30'])
# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('c)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, K0*10**15, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, 'K, $m^2$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(c)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

labels = ['$t$ = $1$ $day$', '$t$ = $5$ $days$', '$t$ = $10$ $days$', '$t$ = $1$ $month$']

plt.figlegend(ncol=5, labels=labels, loc='lower center', fontsize=20, frameon=False)

plt.subplots_adjust(left=0.12, bottom=0.1, right=0.85, top=0.96, wspace=0.4, hspace=0.4)
Path("with_tilda1").mkdir(exist_ok=True)
plt.savefig("with_tilda1/K.png", dpi=300)
plt.close()



fig = plt.figure(figsize=(12, 8))
# plt.style.use('classic')

mpl.rcParams['font.size'] = 20
# mpl.rc('font',family='Times New Roman')
# plt.rc('text', usetex=True)
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
plt.rcParams['mathtext.fontset'] = 'stix'

# plt.subplot(2,2,1)
ax = fig.add_axes([0.1, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(JW1[Time//30, :]), max(JW1[Time//6, :]), max(JW1[Time//3, :]), max(JW1[Time-1, :]))*10**5
var_name_min = 0
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], JW1[Time//30, 0:N//10]*10**5, ls='-', color="k", linewidth=2)*10**5
ax.plot(x[0:N//10], JW1[Time // 6, 0:N//10]*10**5, ls='--', color="k", linewidth=2)*10**5
ax.plot(x[0:N//10], JW1[Time // 3, 0:N//10]*10**5, ls='-.', color="k", linewidth=2)*10**5
ax.plot(x[0:N//10], JW1[Time-1, 0:N//10]*10**5, ls=':', color="k", linewidth=2)*10**5

var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$J_W$, $10^{-5}$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=5\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(a)$', fontstyle='italic', fontsize=20)
# plt.title('a)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, 0, 'x, m', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')

# plt.subplot(2,2,2)
ax = fig.add_axes([0.61, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(JW2[Time//30, :]), max(JW2[Time//6, :]), max(JW2[Time//3, :]), max(JW2[Time-1, :]))*10**5
var_name_min = 0
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], JW2[Time//30, 0:N//10]*10**5, ls='-', color="k", linewidth=2)*10**5
ax.plot(x[0:N//10], JW2[Time // 6, 0:N//10]*10**5, ls='--', color="k", linewidth=2)*10**5
ax.plot(x[0:N//10], JW2[Time // 3, 0:N//10]*10**5, ls='-.', color="k", linewidth=2)*10**5
ax.plot(x[0:N//10], JW2[Time-1, 0:N//10]*10**5, ls=':', color="k", linewidth=2)*10**5

ax.ticklabel_format(style='plain', useOffset=True, axis='y')

# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('b)', loc='center', fontstyle='italic', fontname='Times New Roman')
plt.text(3.05, 0, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$J_W$, $10^{-5}$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=3\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(b)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

# plt.subplot(2,2,3)
ax = fig.add_axes([0.35, 0.15, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(JW3[Time//30, :]), max(JW3[Time//6, :]), max(JW3[Time//3, :]), max(JW3[Time-1, :]))*10**5
var_name_min = 0
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], JW3[Time//30, 0:N//10]*10**5, ls='-', color="k", linewidth=2)*10**5
ax.plot(x[0:N//10], JW3[Time // 6, 0:N//10]*10**5, ls='--', color="k", linewidth=2)*10**5
ax.plot(x[0:N//10], JW3[Time // 3, 0:N//10]*10**5, ls='-.', color="k", linewidth=2)*10**5
ax.plot(x[0:N//10], JW3[Time-1, 0:N//10]*10**5, ls=':', color="k", linewidth=2)*10**5
# plt.legend(['t=0', 't=5', 't=15', 't=30'])
# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('c)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, 0, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$J_W$, $10^{-5}$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(c)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

labels = ['$t$ = $1$ $day$', '$t$ = $5$ $days$', '$t$ = $10$ $days$', '$t$ = $1$ $month$']

plt.figlegend(ncol=5, labels=labels, loc='lower center', fontsize=20, frameon=False)

plt.subplots_adjust(left=0.12, bottom=0.1, right=0.85, top=0.96, wspace=0.4, hspace=0.4)
Path("with_tilda1").mkdir(exist_ok=True)
plt.savefig("with_tilda1/JW.png", dpi=300)
plt.close()


fig = plt.figure(figsize=(12, 8))
# plt.style.use('classic')

mpl.rcParams['font.size'] = 20
# mpl.rc('font',family='Times New Roman')
# plt.rc('text', usetex=True)
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
plt.rcParams['mathtext.fontset'] = 'stix'

# plt.subplot(2,2,1)
ax = fig.add_axes([0.1, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(JA1[Time-1, 0:N+1]) * 1e5
var_name_min = 0
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)

ax.plot(x[0:N//10], JA1[0, 0:N//10]*1e5, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], JA1[Time // 12, 0:N//10]*1e5, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], JA1[Time // 2, 0:N//10]*1e5, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], JA1[Time - 1, 0:N//10]*1e5, ls=':', color="k", linewidth=2)

var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$J_A$ $10^{-5}$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=5\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(a)$', fontstyle='italic', fontsize=20)
# plt.title('a)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, 0, 'x, m', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')

# plt.subplot(2,2,2)
ax = fig.add_axes([0.61, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(JA2[Time-1, 0:N+1]) * 1e5
var_name_min = 0
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)

ax.plot(x[0:N//10], JA2[0, 0:N//10]*1e5, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], JA2[Time // 12, 0:N//10]*1e5, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], JA2[Time // 2, 0:N//10]*1e5, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], JA2[Time - 1, 0:N//10]*1e5, ls=':', color="k", linewidth=2)

ax.ticklabel_format(style='plain', useOffset=True, axis='y')

# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('b)', loc='center', fontstyle='italic', fontname='Times New Roman')
plt.text(3.05, 0, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$J_A$ $10^{-5}$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=3\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(b)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

# plt.subplot(2,2,3)
ax = fig.add_axes([0.35, 0.15, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(JA3[Time-1, 0:N+1]) * 1e5
var_name_min = 0
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)

ax.plot(x[0:N//10], JA3[0, 0:N//10]*1e5, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], JA3[Time // 12, 0:N//10]*1e5, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], JA3[Time // 2, 0:N//10]*1e5, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], JA3[Time - 1, 0:N//10]*1e5, ls=':', color="k", linewidth=2)
# plt.legend(['t=0', 't=5', 't=15', 't=30'])
# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('c)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, 0, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$J_A$ $10^{-5}$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(c)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

labels = ['$t$ = $1$ $day$', '$t$ = $5$ $days$', '$t$ = $10$ $days$', '$t$ = $1$ $month$']

plt.figlegend(ncol=5, labels=labels, loc='lower center', fontsize=20, frameon=False)

plt.subplots_adjust(left=0.12, bottom=0.1, right=0.85, top=0.96, wspace=0.4, hspace=0.4)
Path("with_tilda1").mkdir(exist_ok=True)
plt.savefig("with_tilda1/JA.png", dpi=300)
plt.close()



fig = plt.figure(figsize=(12, 8))
# plt.style.use('classic')

mpl.rcParams['font.size'] = 20
# mpl.rc('font',family='Times New Roman')
# plt.rc('text', usetex=True)
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
plt.rcParams['mathtext.fontset'] = 'stix'

# plt.subplot(2,2,1)
ax = fig.add_axes([0.1, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(JW_komp1[Time - 1, :]) * 1e5
var_name_min = 0
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], JW_komp1[Time//30,0:N//10] * 1e5, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], JW_komp1[Time // 6, 0:N//10] * 1e5, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], JW_komp1[Time // 3, 0:N//10] * 1e5, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], JW_komp1[Time - 1, 0:N//10] * 1e5, ls=':', color="k", linewidth=2)

var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$J_{W_0}$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=5\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(a)$', fontstyle='italic', fontsize=20)
# plt.title('a)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, 0, 'x, m', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')

# plt.subplot(2,2,2)
ax = fig.add_axes([0.61, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(JW_komp2[Time - 1, :]) * 1e5
var_name_min = 0
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], JW_komp2[Time//30,0:N//10] * 1e5, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], JW_komp2[Time // 6, 0:N//10] * 1e5, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], JW_komp2[Time // 3, 0:N//10] * 1e5, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], JW_komp2[Time - 1, 0:N//10] * 1e5, ls=':', color="k", linewidth=2)

ax.ticklabel_format(style='plain', useOffset=True, axis='y')

# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('b)', loc='center', fontstyle='italic', fontname='Times New Roman')
plt.text(3.05, 0, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$J_{W_0}$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=3\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(b)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

# plt.subplot(2,2,3)
ax = fig.add_axes([0.35, 0.15, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(JW_komp3[Time - 1, :]) * 1e5
var_name_min = 0
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], JW_komp3[Time//30,0:N//10] * 1e5, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], JW_komp3[Time // 6, 0:N//10] * 1e5, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], JW_komp3[Time // 3, 0:N//10] * 1e5, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], JW_komp3[Time - 1, 0:N//10] * 1e5, ls=':', color="k", linewidth=2)
# plt.legend(['t=0', 't=5', 't=15', 't=30'])
# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('c)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, 0, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$J_{W_0}$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(c)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

labels = ['$t$ = $1$ $day$', '$t$ = $5$ $days$', '$t$ = $10$ $days$', '$t$ = $1$ $month$']

plt.figlegend(ncol=5, labels=labels, loc='lower center', fontsize=20, frameon=False)

plt.subplots_adjust(left=0.12, bottom=0.1, right=0.85, top=0.96, wspace=0.4, hspace=0.4)
Path("with_tilda1").mkdir(exist_ok=True)
plt.savefig("with_tilda1/JW0.png", dpi=300)
plt.close()



fig = plt.figure(figsize=(12, 8))
# plt.style.use('classic')

mpl.rcParams['font.size'] = 20
# mpl.rc('font',family='Times New Roman')
# plt.rc('text', usetex=True)
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
plt.rcParams['mathtext.fontset'] = 'stix'

# plt.subplot(2,2,1)
ax = fig.add_axes([0.1, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = a0
var_name_min = min(a1[Time - 1, :])
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], a1[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], a1[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], a1[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], a1[Time - 1, 0:N//10], ls=':', color="k", linewidth=2)
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$a$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=5\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(a)$', fontstyle='italic', fontsize=20)
# plt.title('a)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')

# plt.subplot(2,2,2)
ax = fig.add_axes([0.61, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = a0
var_name_min = min(a2[Time - 1, :])
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], a2[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], a2[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], a2[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], a2[Time - 1, 0:N//10], ls=':', color="k", linewidth=2)

ax.ticklabel_format(style='plain', useOffset=True, axis='y')

# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('b)', loc='center', fontstyle='italic', fontname='Times New Roman')
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$a$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=3\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(b)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)

# plt.subplot(2,2,3)
ax = fig.add_axes([0.35, 0.15, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = a0
var_name_min = min(a3[Time - 1, :])
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], a3[Time // 30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], a3[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], a3[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], a3[Time - 1, 0:N//10], ls=':', color="k", linewidth=2)
# plt.legend(['t=0', 't=5', 't=15', 't=30'])
# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('c)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$a$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(c)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)

labels = ['$t$ = $1$ $day$', '$t$ = $5$ $days$', '$t$ = $10$ $days$', '$t$ = $1$ $month$']

plt.figlegend(ncol=5, labels=labels, loc='lower center', fontsize=20, frameon=False)

plt.subplots_adjust(left=0.12, bottom=0.1, right=0.85, top=0.96, wspace=0.4, hspace=0.4)
Path("with_tilda1").mkdir(exist_ok=True)
plt.savefig("with_tilda1/a.png", dpi=300)
plt.close()



fig = plt.figure(figsize=(12, 8))
# plt.style.use('classic')

mpl.rcParams['font.size'] = 20
# mpl.rc('font',family='Times New Roman')
# plt.rc('text', usetex=True)
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
plt.rcParams['mathtext.fontset'] = 'stix'

# plt.subplot(2,2,1)
ax = fig.add_axes([0.1, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(sW1[Time - 1, :]), max(sW1[Time//3, :]), max(sW1[Time//6, :]), max(sW1[Time//30, :]))
var_name_min = min(min(sW1[Time - 1, :]), min(sW1[Time//3, :]), min(sW1[Time//6, :]), min(sW1[Time//30, :]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], sW1[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], sW1[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], sW1[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], sW1[Time - 1, 0:N//10], ls=':', color="k", linewidth=2)
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$S_W$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=5\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(a)$', fontstyle='italic', fontsize=20)
# plt.title('a)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')

# plt.subplot(2,2,2)
ax = fig.add_axes([0.61, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(sW2[Time - 1, :]), max(sW2[Time//3, :]), max(sW2[Time//6, :]), max(sW2[Time//30, :]))
var_name_min = min(min(sW1[Time - 1, :]), min(sW1[Time//3, :]), min(sW1[Time//6, :]), min(sW1[Time//30, :]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], sW2[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], sW2[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], sW2[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], sW2[Time - 1, 0:N//10], ls=':', color="k", linewidth=2)

ax.ticklabel_format(style='plain', useOffset=True, axis='y')

# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('b)', loc='center', fontstyle='italic', fontname='Times New Roman')
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$S_W$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=3\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(b)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

# plt.subplot(2,2,3)
ax = fig.add_axes([0.35, 0.15, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(sW3[Time - 1, :]), max(sW3[Time//3, :]), max(sW3[Time//6, :]), max(sW3[Time//30, :]))
var_name_min = min(min(sW1[Time - 1, :]), min(sW1[Time//3, :]), min(sW1[Time//6, :]), min(sW1[Time//30, :]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], sW3[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], sW3[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], sW3[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], sW3[Time - 1, 0:N//10], ls=':', color="k", linewidth=2)
# plt.legend(['t=0', 't=5', 't=15', 't=30'])
# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('c)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$S_W$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(c)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

labels = ['$t$ = $1$ $day$', '$t$ = $5$ $days$', '$t$ = $10$ $days$', '$t$ = $1$ $month$']

plt.figlegend(ncol=5, labels=labels, loc='lower center', fontsize=20, frameon=False)

plt.subplots_adjust(left=0.12, bottom=0.1, right=0.85, top=0.96, wspace=0.4, hspace=0.4)
Path("with_tilda1").mkdir(exist_ok=True)
plt.savefig("with_tilda1/sW.png", dpi=300)
plt.close()




fig = plt.figure(figsize=(12, 8))
# plt.style.use('classic')

mpl.rcParams['font.size'] = 20
# mpl.rc('font',family='Times New Roman')
# plt.rc('text', usetex=True)
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
plt.rcParams['mathtext.fontset'] = 'stix'

# plt.subplot(2,2,1)
ax = fig.add_axes([0.1, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(roW1[Time//30, :]), max(roW1[Time//6, :]), max(roW1[Time//3, :]), max(roW1[Time-1, :]))
var_name_min = min(min(roW1[Time//30, :]), min(roW1[Time//6, :]), min(roW1[Time//3, :]), min(roW1[Time-1, :]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], roW1[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], roW1[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], roW1[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], roW1[Time - 1, 0:N//10], ls=':', color="k", linewidth=2)
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, r'$\rho_W,$ $kg/m^3$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=5\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(a)$', fontstyle='italic', fontsize=20)
# plt.title('a)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')

# plt.subplot(2,2,2)
ax = fig.add_axes([0.61, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(roW2[Time//30, :]), max(roW2[Time//6, :]), max(roW2[Time//3, :]), max(roW2[Time-1, :]))
var_name_min = min(min(roW2[Time//30, :]), min(roW2[Time//6, :]), min(roW2[Time//3, :]), min(roW2[Time-1, :]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], roW2[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], roW2[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], roW2[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], roW2[Time - 1, 0:N//10], ls=':', color="k", linewidth=2)

ax.ticklabel_format(style='plain', useOffset=True, axis='y')

# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('b)', loc='center', fontstyle='italic', fontname='Times New Roman')
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, r'$\rho_W,$ $kg/m^3$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=3\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(b)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

# plt.subplot(2,2,3)
ax = fig.add_axes([0.35, 0.15, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(roW3[Time//30, :]), max(roW3[Time//6, :]), max(roW3[Time//3, :]), max(roW3[Time-1, :]))
var_name_min = min(min(roW3[Time//30, :]), min(roW3[Time//6, :]), min(roW3[Time//3, :]), min(roW3[Time-1, :]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], roW3[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], roW3[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], roW3[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], roW3[Time - 1, 0:N//10], ls=':', color="k", linewidth=2)
# plt.legend(['t=0', 't=5', 't=15', 't=30'])
# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('c)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, r'$\rho_W,$ $kg/m^3$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(c)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

labels = ['$t$ = $1$ $day$', '$t$ = $5$ $days$', '$t$ = $10$ $days$', '$t$ = $1$ $month$']

plt.figlegend(ncol=5, labels=labels, loc='lower center', fontsize=20, frameon=False)

plt.subplots_adjust(left=0.12, bottom=0.1, right=0.85, top=0.96, wspace=0.4, hspace=0.4)
Path("with_tilda1").mkdir(exist_ok=True)
plt.savefig("with_tilda1/roW.png", dpi=300)
plt.close()




fig = plt.figure(figsize=(12, 8))
# plt.style.use('classic')

mpl.rcParams['font.size'] = 20
# mpl.rc('font',family='Times New Roman')
# plt.rc('text', usetex=True)
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
plt.rcParams['mathtext.fontset'] = 'stix'

# plt.subplot(2,2,1)
ax = fig.add_axes([0.1, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(roO1[Time//30, :]), max(roO1[Time//6, :]), max(roO1[Time // 3, :]), max(roO1[Time-1, :]))
var_name_min = min(min(roO1[Time//30, :]), min(roO1[Time//6, :]), min(roO1[Time // 3, :]), min(roO1[Time-1, :]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)

ax.plot(x[0:N//10], roO1[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], roO1[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], roO1[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], roO1[Time - 1, 0:N//10], ls=':', color="k", linewidth=2)
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, r'$\rho_O,$ $kg/m^3$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=5\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(a)$', fontstyle='italic', fontsize=20)
# plt.title('a)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')

# plt.subplot(2,2,2)
ax = fig.add_axes([0.61, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(roO2[Time//30, :]), max(roO2[Time//6, :]), max(roO2[Time // 3, :]), max(roO2[Time-1, :]))
var_name_min = min(min(roO2[Time//30, :]), min(roO2[Time//6, :]), min(roO2[Time // 3, :]), min(roO2[Time-1, :]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)

ax.plot(x[0:N//10], roO2[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], roO2[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], roO2[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], roO2[Time - 1, 0:N//10], ls=':', color="k", linewidth=2)

ax.ticklabel_format(style='plain', useOffset=True, axis='y')

# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('b)', loc='center', fontstyle='italic', fontname='Times New Roman')
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, r'$\rho_O,$ $kg/m^3$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=3\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(b)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

# plt.subplot(2,2,3)
ax = fig.add_axes([0.35, 0.15, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(roO3[Time//30, :]), max(roO3[Time//6, :]), max(roO3[Time // 3, :]), max(roO3[Time-1, :]))
var_name_min = min(min(roO3[Time//30, :]), min(roO3[Time//6, :]), min(roO3[Time // 3, :]), min(roO3[Time-1, :]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)

ax.plot(x[0:N//10], roO3[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], roO3[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], roO3[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], roO3[Time - 1, 0:N//10], ls=':', color="k", linewidth=2)
# plt.legend(['t=0', 't=5', 't=15', 't=30'])
# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('c)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, r'$\rho_O,$ $kg/m^3$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(c)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

labels = ['$t$ = $1$ $day$', '$t$ = $5$ $days$', '$t$ = $10$ $days$', '$t$ = $1$ $month$']

plt.figlegend(ncol=5, labels=labels, loc='lower center', fontsize=20, frameon=False)

plt.subplots_adjust(left=0.12, bottom=0.1, right=0.85, top=0.96, wspace=0.4, hspace=0.4)
Path("with_tilda1").mkdir(exist_ok=True)
plt.savefig("with_tilda1/roO.png", dpi=300)
plt.close()





fig = plt.figure(figsize=(12, 8))
# plt.style.use('classic')

mpl.rcParams['font.size'] = 20
# mpl.rc('font',family='Times New Roman')
# plt.rc('text', usetex=True)
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
plt.rcParams['mathtext.fontset'] = 'stix'

# plt.subplot(2,2,1)
ax = fig.add_axes([0.1, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(cW1[Time // 30, :]), max(cW1[Time // 6, :]), max(cW1[Time // 3, :]), max(cW1[Time-1, :]))
var_name_min = min(min(cW1[Time // 30, :]), min(cW1[Time // 6, :]), min(cW1[Time // 3, :]), min(cW1[Time-1, :]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], cW1[Time // 30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], cW1[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], cW1[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], cW1[Time-1, 0:N//10], ls=':', color="k", linewidth=2)
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$c_W$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=5\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(a)$', fontstyle='italic', fontsize=20)
# plt.title('a)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')

# plt.subplot(2,2,2)
ax = fig.add_axes([0.61, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(cW2[Time // 30, :]), max(cW2[Time // 6, :]), max(cW2[Time // 3, :]), max(cW2[Time-1, :]))
var_name_min = min(min(cW2[Time // 30, :]), min(cW2[Time // 6, :]), min(cW2[Time // 3, :]), min(cW2[Time-1, :]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], cW2[Time // 30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], cW2[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], cW2[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], cW2[Time-1, 0:N//10], ls=':', color="k", linewidth=2)

ax.ticklabel_format(style='plain', useOffset=True, axis='y')

# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('b)', loc='center', fontstyle='italic', fontname='Times New Roman')
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$c_W$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=3\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(b)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)

# plt.subplot(2,2,3)
ax = fig.add_axes([0.35, 0.15, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(cW3[Time // 30, :]), max(cW3[Time // 6, :]), max(cW3[Time // 3, :]), max(cW3[Time-1, :]))
var_name_min = min(min(cW3[Time // 30, :]), min(cW3[Time // 6, :]), min(cW3[Time // 3, :]), min(cW3[Time-1, :]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], cW3[Time // 30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], cW3[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], cW3[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], cW3[Time-1, 0:N//10], ls=':', color="k", linewidth=2)
# plt.legend(['t=0', 't=5', 't=15', 't=30'])
# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('c)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$c_W$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(c)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)

labels = ['$t$ = $1$ $day$', '$t$ = $5$ $days$', '$t$ = $10$ $days$', '$t$ = $1$ $month$']

plt.figlegend(ncol=5, labels=labels, loc='lower center', fontsize=20, frameon=False)

plt.subplots_adjust(left=0.12, bottom=0.1, right=0.85, top=0.96, wspace=0.4, hspace=0.4)
Path("with_tilda1").mkdir(exist_ok=True)
plt.savefig("with_tilda1/cW.png", dpi=300)
plt.close()



fig = plt.figure(figsize=(12, 8))
# plt.style.use('classic')

mpl.rcParams['font.size'] = 20
# mpl.rc('font',family='Times New Roman')
# plt.rc('text', usetex=True)
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
plt.rcParams['mathtext.fontset'] = 'stix'

# plt.subplot(2,2,1)
ax = fig.add_axes([0.1, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(cS1[Time // 30, :]), max(cS1[Time // 6, :]), max(cS1[Time // 3, :]), max(cS1[Time-1, :]))*10**2
var_name_min = min(min(cS1[Time // 30, :]), min(cS1[Time // 6, :]), min(cS1[Time // 3, :]), min(cS1[Time-1, :]))*10**2
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], cS1[Time // 30, 0:N//10]*10**2, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], cS1[Time // 6, 0:N//10]*10**2, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], cS1[Time // 3, 0:N//10]*10**2, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], cS1[Time - 1, 0:N//10]*10**2, ls=':', color="k", linewidth=2)
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$c_S$, $10^{-2}$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=5\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(a)$', fontstyle='italic', fontsize=20)
# plt.title('a)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')

# plt.subplot(2,2,2)
ax = fig.add_axes([0.61, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(cS2[Time // 30, :]), max(cS2[Time // 6, :]), max(cS2[Time // 3, :]), max(cS2[Time-1, :]))*10**2
var_name_min = min(min(cS2[Time // 30, :]), min(cS2[Time // 6, :]), min(cS2[Time // 3, :]), min(cS2[Time-1, :]))*10**2
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], cS2[Time // 30, 0:N//10]*10**2, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], cS2[Time // 6, 0:N//10]*10**2, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], cS2[Time // 3, 0:N//10]*10**2, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], cS2[Time - 1, 0:N//10]*10**2, ls=':', color="k", linewidth=2)

ax.ticklabel_format(style='plain', useOffset=True, axis='y')

# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('b)', loc='center', fontstyle='italic', fontname='Times New Roman')
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$c_S$, $10^{-2}$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=3\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(b)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)

# plt.subplot(2,2,3)
ax = fig.add_axes([0.35, 0.15, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(cS3[Time // 30, :]), max(cS3[Time // 6, :]), max(cS3[Time // 3, :]), max(cS3[Time-1, :]))*10**2
var_name_min = min(min(cS3[Time // 30, :]), min(cS3[Time // 6, :]), min(cS3[Time // 3, :]), min(cS3[Time-1, :]))*10**2
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], cS3[Time // 30, 0:N//10]*10**2, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], cS3[Time // 6, 0:N//10]*10**2, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], cS3[Time // 3, 0:N//10]*10**2, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], cS3[Time - 1, 0:N//10]*10**2, ls=':', color="k", linewidth=2)
# plt.legend(['t=0', 't=5', 't=15', 't=30'])
# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('c)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, r'$c_S$, $10^{-2}$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(c)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)

labels = ['$t$ = $1$ $day$', '$t$ = $5$ $days$', '$t$ = $10$ $days$', '$t$ = $1$ $month$']

plt.figlegend(ncol=5, labels=labels, loc='lower center', fontsize=20, frameon=False)

plt.subplots_adjust(left=0.12, bottom=0.1, right=0.85, top=0.96, wspace=0.4, hspace=0.4)
Path("with_tilda1").mkdir(exist_ok=True)
plt.savefig("with_tilda1/cS.png", dpi=300)
plt.close()




fig = plt.figure(figsize=(12, 8))
# plt.style.use('classic')

mpl.rcParams['font.size'] = 20
# mpl.rc('font',family='Times New Roman')
# plt.rc('text', usetex=True)
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
plt.rcParams['mathtext.fontset'] = 'stix'

# plt.subplot(2,2,1)
ax = fig.add_axes([0.1, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(cHS1[Time//30, :]), max(cHS1[Time//6, :]), max(cHS1[Time//3, :]), max(cHS1[Time-1, :]))*10**2
var_name_min = min(min(cHS1[Time//30, :]), min(cHS1[Time//6, :]), min(cHS1[Time//3, :]), min(cHS1[Time-1, :]))*10**2
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)

ax.plot(x[0:N//10], cHS1[Time//30, 0:N//10]*10**2, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], cHS1[Time // 6, 0:N//10]*10**2, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], cHS1[Time // 3, 0:N//10]*10**2, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], cHS1[Time - 1, 0:N//10]*10**2, ls=':', color="k", linewidth=2)
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$c_{HS}$, $10^{-2}$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=5\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(a)$', fontstyle='italic', fontsize=20)
# plt.title('a)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')

# plt.subplot(2,2,2)
ax = fig.add_axes([0.61, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(cHS2[Time//30, :]), max(cHS2[Time//6, :]), max(cHS2[Time//3, :]), max(cHS2[Time-1, :]))*10**2
var_name_min = min(min(cHS2[Time//30, :]), min(cHS2[Time//6, :]), min(cHS2[Time//3, :]), min(cHS2[Time-1, :]))*10**2
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)

ax.plot(x[0:N//10], cHS2[Time//30, 0:N//10]*10**2, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], cHS2[Time // 6, 0:N//10]*10**2, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], cHS2[Time // 3, 0:N//10]*10**2, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], cHS2[Time - 1, 0:N//10]*10**2, ls=':', color="k", linewidth=2)

ax.ticklabel_format(style='plain', useOffset=True, axis='y')

# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('b)', loc='center', fontstyle='italic', fontname='Times New Roman')
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$c_{HS}$, $10^{-2}$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=3\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(b)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

# plt.subplot(2,2,3)
ax = fig.add_axes([0.35, 0.15, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(cHS3[Time//30, :]), max(cHS3[Time//6, :]), max(cHS3[Time//3, :]), max(cHS3[Time-1, :]))*10**2
var_name_min = min(min(cHS3[Time//30, :]), min(cHS3[Time//6, :]), min(cHS3[Time//3, :]), min(cHS3[Time-1, :]))*10**2
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)

ax.plot(x[0:N//10], cHS3[Time//30, 0:N//10]*10**2, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], cHS3[Time // 6, 0:N//10]*10**2, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], cHS3[Time // 3, 0:N//10]*10**2, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], cHS3[Time - 1, 0:N//10]*10**2, ls=':', color="k", linewidth=2)
# plt.legend(['t=0', 't=5', 't=15', 't=30'])
# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('c)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$c_{HS}$, $10^{-2}$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(c)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

labels = ['$t$ = $1$ $day$', '$t$ = $5$ $days$', '$t$ = $10$ $days$', '$t$ = $1$ $month$']

plt.figlegend(ncol=5, labels=labels, loc='lower center', fontsize=20, frameon=False)

plt.subplots_adjust(left=0.12, bottom=0.1, right=0.85, top=0.96, wspace=0.4, hspace=0.4)
Path("with_tilda1").mkdir(exist_ok=True)
plt.savefig("with_tilda1/cHS.png", dpi=300)
plt.close()



fig = plt.figure(figsize=(12, 8))
# plt.style.use('classic')

mpl.rcParams['font.size'] = 20
# mpl.rc('font',family='Times New Roman')
# plt.rc('text', usetex=True)
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
plt.rcParams['mathtext.fontset'] = 'stix'

# plt.subplot(2,2,1)
ax = fig.add_axes([0.1, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(myuW1[Time//30,:]), max(myuW1[Time//6,:]), max(myuW1[Time//3,:]), max(myuW1[Time-1,:]))*10**4
var_name_min = min(min(myuW1[Time//30,:]), min(myuW1[Time//6,:]), min(myuW1[Time//3,:]), min(myuW1[Time-1,:]))*10**4
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], myuW1[Time//30, 0:N//10]*10**4, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], myuW1[Time // 6, 0:N//10]*10**4, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], myuW1[Time // 3, 0:N//10]*10**4, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], myuW1[Time - 1, 0:N//10]*10**4, ls=':', color="k", linewidth=2)
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, r'$\mu_W$, $10^{-4}$ $Pa\cdot s$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=5\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(a)$', fontstyle='italic', fontsize=20)
# plt.title('a)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')

# plt.subplot(2,2,2)
ax = fig.add_axes([0.61, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(myuW2[Time//30,:]), max(myuW2[Time//6,:]), max(myuW2[Time//3,:]), max(myuW2[Time-1,:]))*10**4
var_name_min = min(min(myuW2[Time//30,:]), min(myuW2[Time//6,:]), min(myuW2[Time//3,:]), min(myuW2[Time-1,:]))*10**4
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], myuW2[Time//30, 0:N//10]*10**4, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], myuW2[Time // 6, 0:N//10]*10**4, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], myuW2[Time // 3, 0:N//10]*10**4, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], myuW2[Time - 1, 0:N//10]*10**4, ls=':', color="k", linewidth=2)

ax.ticklabel_format(style='plain', useOffset=True, axis='y')

# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('b)', loc='center', fontstyle='italic', fontname='Times New Roman')
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, r'$\mu_W$, $10^{-4}$ $Pa\cdot s$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=3\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(b)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)

# plt.subplot(2,2,3)
ax = fig.add_axes([0.35, 0.15, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(myuW3[Time//30,:]), max(myuW3[Time//6,:]), max(myuW3[Time//3,:]), max(myuW3[Time-1,:]))*10**4
var_name_min = min(min(myuW3[Time//30,:]), min(myuW3[Time//6,:]), min(myuW3[Time//3,:]), min(myuW3[Time-1,:]))*10**4
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], myuW3[Time//30, 0:N//10]*10**4, ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], myuW3[Time // 6, 0:N//10]*10**4, ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], myuW3[Time // 3, 0:N//10]*10**4, ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], myuW3[Time - 1, 0:N//10]*10**4, ls=':', color="k", linewidth=2)
# plt.legend(['t=0', 't=5', 't=15', 't=30'])
# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('c)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, r'$\mu_W$, $10^{-4}$ $Pa\cdot s$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(c)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)

labels = ['$t$ = $1$ $day$', '$t$ = $5$ $days$', '$t$ = $10$ $days$', '$t$ = $1$ $month$']

plt.figlegend(ncol=5, labels=labels, loc='lower center', fontsize=20, frameon=False)

plt.subplots_adjust(left=0.12, bottom=0.1, right=0.85, top=0.96, wspace=0.4, hspace=0.4)
Path("with_tilda1").mkdir(exist_ok=True)
plt.savefig("with_tilda1/myuW.png", dpi=300)
plt.close()




fig = plt.figure(figsize=(12, 8))
# plt.style.use('classic')

mpl.rcParams['font.size'] = 20
# mpl.rc('font',family='Times New Roman')
# plt.rc('text', usetex=True)
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
plt.rcParams['mathtext.fontset'] = 'stix'

# plt.subplot(2,2,1)
ax = fig.add_axes([0.1, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(kW1[Time//30, :]), max(kW1[Time//6, :]), max(kW1[Time//3, :]), max(kW1[Time-1, :]))
var_name_min = min(min(kW1[Time//30, :]), min(kW1[Time//6, :]), min(kW1[Time//3, :]), min(kW1[Time-1, :]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], kW1[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], kW1[Time//6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], kW1[Time//3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], kW1[Time-1, 0:N//10], ls=':', color="k", linewidth=2)
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$k_W$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=5\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(a)$', fontstyle='italic', fontsize=20)
# plt.title('a)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')

# plt.subplot(2,2,2)
ax = fig.add_axes([0.61, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(kW2[Time//30, :]), max(kW2[Time//6, :]), max(kW2[Time//3, :]), max(kW2[Time-1, :]))
var_name_min = min(min(kW2[Time//30, :]), min(kW2[Time//6, :]), min(kW2[Time//3, :]), min(kW2[Time-1, :]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], kW2[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], kW2[Time//6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], kW2[Time//3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], kW2[Time-1, 0:N//10], ls=':', color="k", linewidth=2)

ax.ticklabel_format(style='plain', useOffset=True, axis='y')

# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('b)', loc='center', fontstyle='italic', fontname='Times New Roman')
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$k_W$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=3\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(b)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)

# plt.subplot(2,2,3)
ax = fig.add_axes([0.35, 0.15, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(kW3[Time//30, :]), max(kW3[Time//6, :]), max(kW3[Time//3, :]), max(kW3[Time-1, :]))
var_name_min = min(min(kW3[Time//30, :]), min(kW3[Time//6, :]), min(kW3[Time//3, :]), min(kW3[Time-1, :]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(x[0:N//10], kW3[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], kW3[Time//6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], kW3[Time//3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], kW3[Time-1, 0:N//10], ls=':', color="k", linewidth=2)
# plt.legend(['t=0', 't=5', 't=15', 't=30'])
# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('c)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$k_W$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(c)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)

labels = ['$t$ = $1$ $day$', '$t$ = $5$ $days$', '$t$ = $10$ $days$', '$t$ = $1$ $month$']

plt.figlegend(ncol=5, labels=labels, loc='lower center', fontsize=20, frameon=False)

plt.subplots_adjust(left=0.12, bottom=0.1, right=0.85, top=0.96, wspace=0.4, hspace=0.4)
Path("with_tilda1").mkdir(exist_ok=True)
plt.savefig("with_tilda1/kW.png", dpi=300)
plt.close()




fig = plt.figure(figsize=(12, 8))
# plt.style.use('classic')

mpl.rcParams['font.size'] = 20
# mpl.rc('font',family='Times New Roman')
# plt.rc('text', usetex=True)
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
plt.rcParams['mathtext.fontset'] = 'stix'

# plt.subplot(2,2,1)
ax = fig.add_axes([0.1, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(kO1[Time//30, :]), max(kO1[Time//6, :]), max(kO1[Time//3, :]), max(kO1[Time-1, :]))
var_name_min = min(min(kO1[Time//30, :]), min(kO1[Time//6, :]), min(kO1[Time//3, :]), min(kO1[Time-1, :]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)

ax.plot(x[0:N//10], kO1[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], kO1[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], kO1[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], kO1[Time - 1, 0:N//10], ls=':', color="k", linewidth=2)
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$k_O$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=5\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(a)$', fontstyle='italic', fontsize=20)
# plt.title('a)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')

# plt.subplot(2,2,2)
ax = fig.add_axes([0.61, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(kO2[Time//30, :]), max(kO2[Time//6, :]), max(kO2[Time//3, :]), max(kO2[Time-1, :]))
var_name_min = min(min(kO2[Time//30, :]), min(kO2[Time//6, :]), min(kO2[Time//3, :]), min(kO2[Time-1, :]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)

ax.plot(x[0:N//10], kO2[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], kO2[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], kO2[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], kO2[Time - 1, 0:N//10], ls=':', color="k", linewidth=2)

ax.ticklabel_format(style='plain', useOffset=True, axis='y')

# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('b)', loc='center', fontstyle='italic', fontname='Times New Roman')
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$k_O$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=3\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(b)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)

# plt.subplot(2,2,3)
ax = fig.add_axes([0.35, 0.15, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, 3)
var_name_max = max(max(kO3[Time//30, :]), max(kO3[Time//6, :]), max(kO3[Time//3, :]), max(kO3[Time-1, :]))
var_name_min = min(min(kO3[Time//30, :]), min(kO3[Time//6, :]), min(kO3[Time//3, :]), min(kO3[Time-1, :]))
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)

ax.plot(x[0:N//10], kO3[Time//30, 0:N//10], ls='-', color="k", linewidth=2)
ax.plot(x[0:N//10], kO3[Time // 6, 0:N//10], ls='--', color="k", linewidth=2)
ax.plot(x[0:N//10], kO3[Time // 3, 0:N//10], ls='-.', color="k", linewidth=2)
ax.plot(x[0:N//10], kO3[Time - 1, 0:N//10], ls=':', color="k", linewidth=2)
# plt.legend(['t=0', 't=5', 't=15', 't=30'])
# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('c)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(3.05, var_name_min, 'x, m', fontstyle='italic', fontsize=20)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$k_O$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(1.5, abc_place, r'$(c)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{0.6}', f'{1.2}', f'{1.8}', f'{2.4}', f'{3}']
plt.xticks([0, 0.6, 1.2, 1.8, 2.4, 3], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(round(var_name_min + i * y_step, 3))
plt.yticks(y_ticks)

labels = ['$t$ = $1$ $day$', '$t$ = $5$ $days$', '$t$ = $10$ $days$', '$t$ = $1$ $month$']

plt.figlegend(ncol=5, labels=labels, loc='lower center', fontsize=20, frameon=False)

plt.subplots_adjust(left=0.12, bottom=0.1, right=0.85, top=0.96, wspace=0.4, hspace=0.4)
Path("with_tilda1").mkdir(exist_ok=True)
plt.savefig("with_tilda1/kO.png", dpi=300)
plt.close()





t = [j*tau for j in range(Time+1)]
TT = tMax // 86400
fig = plt.figure(figsize=(12, 8))
# plt.style.use('classic')

mpl.rcParams['font.size'] = 20
# mpl.rc('font',family='Times New Roman')
# plt.rc('text', usetex=True)
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman"] + plt.rcParams["font.serif"]
plt.rcParams['mathtext.fontset'] = 'stix'

# plt.subplot(2,2,1)
ax = fig.add_axes([0.1, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, tMax)
var_name_max = max(xf1)
var_name_min = 0
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)

ax.plot(t, xf1, ls='-', color="k", linewidth=2)

var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$x_f$, $m$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=5\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(tMax//2, abc_place, r'$(a)$', fontstyle='italic', fontsize=20)
# plt.title('a)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)
plt.text(tMax*1.02, 0, 't, day', fontstyle='italic', fontsize=20)
labels = ['0', f'{TT//5}', f'{2*TT//5}', f'{3*TT//5}', f'{4*TT//5}', f'{TT}']
plt.xticks([0, tMax//5, 2*tMax//5, 3*tMax//5, 4*tMax//5, tMax], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
# plt.yticks(y_ticks)
# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')

# plt.subplot(2,2,2)
ax = fig.add_axes([0.60, 0.62, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, tMax)
var_name_max = max(xf2)
var_name_min = 0
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)

ax.plot(t, xf2, ls='-', color="k", linewidth=2)

# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('b)', loc='center', fontstyle='italic', fontname='Times New Roman')

# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$x_f$, $m$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=3\cdot10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(tMax*1.02, 0, 't, day', fontstyle='italic', fontsize=20)
plt.text(tMax//2, abc_place, r'$(b)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{TT//5}', f'{2*TT//5}', f'{3*TT//5}', f'{4*TT//5}', f'{TT}']
plt.xticks([0, tMax//5, 2*tMax//5, 3*tMax//5, 4*tMax//5, tMax], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
plt.yticks(y_ticks)

# plt.subplot(2,2,3)
ax = fig.add_axes([0.35, 0.15, 0.34, 0.31])
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.yaxis.set_ticks_position('left')
ax.xaxis.set_ticks_position('bottom')
ax.set_xlim(0, tMax)
var_name_max = max(xf3)
var_name_min = 0
ax.set_ylim(var_name_min - (var_name_max - var_name_min) * 0.0001, var_name_max + (var_name_max - var_name_min) * 0.001)
ax.plot(t, xf3, ls='-', color="k", linewidth=2)
# plt.legend(['t=0', 't=5', 't=15', 't=30'])
# plt.text(180, 0.5, r'$\beta=5*10^{-9}Pа^{-1}$', fontstyle='italic', fontsize=20)
# plt.title('c)', loc='center', fontstyle='italic', fontname='Times New Roman')
# plt.arrow(0.1, 0.5, 0.5, 0.5,
#          head_width=0.05,
#          head_length=0.1,
#          fc='k',
#          ec='k',
#          clip_on=False)

# plt.ylabel('P,   \n$10^6$Па', loc='top', rotation=0, fontstyle='italic')
var_name_place = var_name_max + (var_name_max - var_name_min) * 0.07
plt.text(0, var_name_place, '$x_f$, $m$', fontstyle='italic')
betta_place = var_name_min + (var_name_max - var_name_min) * 0.2
# plt.text(20, betta_place, r'$\beta_{m}=10^{-8}Пa^{-1}$', fontstyle='italic', fontsize=20)
abc_place = var_name_max + (var_name_max - var_name_min) * 0.05
plt.text(tMax*1.02, 0, 't, day', fontstyle='italic', fontsize=20)
plt.text(tMax//2, abc_place, r'$(c)$', fontstyle='italic', fontsize=20)
labels = ['0', f'{TT//5}', f'{2*TT//5}', f'{3*TT//5}', f'{4*TT//5}', f'{TT}']
plt.xticks([0, tMax//5, 2*tMax//5, 3*tMax//5, 4*tMax//5, tMax], labels)
y_step = (var_name_max - var_name_min) / 4
y_ticks = []
for i in range(5):
    y_ticks.append(var_name_min + i * y_step)
# plt.yticks(y_ticks)

labels = ['$t$ = $1$ $day$', '$t$ = $5$ $days$', '$t$ = $10$ $days$', '$t$ = $1$ $month$']

plt.figlegend(ncol=5, labels=labels, loc='lower center', fontsize=20, frameon=False)

plt.subplots_adjust(left=0.12, bottom=0.1, right=0.85, top=0.96, wspace=0.4, hspace=0.4)
Path("with_tilda1").mkdir(exist_ok=True)
plt.savefig("with_tilda1/xf.png", dpi=300)
plt.close()