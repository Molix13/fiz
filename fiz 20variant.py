import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

out = Path(__file__).resolve().parent

# Задание 12
L, C, I0 = 0.2, 5e-6, 0.3
omega0 = 1 / np.sqrt(L * C)
T = 2 * np.pi / omega0
t = np.linspace(0, 5 * T, 2000)
I = I0 * np.cos(omega0 * t)
print(f'12: omega = {omega0:.2f} рад/с; T = {T:.6f} с; Wmax = {L*I0**2/2:.6f} Дж')
plt.figure(figsize=(9, 4))
plt.plot(t * 1000, I, label='I(t)')
plt.axhline(0, linewidth=0.7)
plt.xlabel('Время t, мс')
plt.ylabel('Сила тока I, А')
plt.title('Задание 12. Колебания силы тока')
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(out / 'task12_current.png', dpi=180)

# Задание 13
m, A0, beta, f = 0.020, 0.018, 0.15, 2
omega = 2 * np.pi * f
k = m * (omega**2 + beta**2)
t5 = np.log(5) / (2 * beta)
t = np.linspace(0, 15, 4000)
A = A0 * np.exp(-beta * t)
x = A * np.cos(omega * t)
print(f'13: k = {k:.6f} Н/м; t = {t5:.6f} с (приближение слабого затухания)')
plt.figure(figsize=(9, 4))
plt.plot(t, x * 1000, label='x(t)')
plt.plot(t, A * 1000, '--', label='Огибающая')
plt.plot(t, -A * 1000, '--')
plt.xlabel('Время t, с')
plt.ylabel('Смещение x, мм')
plt.title('Задание 13. Затухающие колебания груза')
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(out / 'task13_displacement.png', dpi=180)

plt.figure(figsize=(9, 4))
plt.plot(t, np.exp(-2 * beta * t), label='E(t)/E(0) (приближение)')
plt.axhline(0.2, linestyle='--', label='E/E(0) = 1/5')
plt.axvline(t5, linestyle=':', label=f't = {t5:.2f} с')
plt.scatter([t5], [0.2])
plt.xlabel('Время t, с')
plt.ylabel('Относительная энергия')
plt.title('Задание 13. Убывание энергии')
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(out / 'task13_energy.png', dpi=180)
plt.show()
