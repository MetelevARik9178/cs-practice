import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)

#1

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

fig1, ax1 = plt.subplots()

ax1.set_title('Посещения библиотеки за неделю')

ax1.set_xlabel('День недели')

ax1.set_ylabel('Посетители, чел.')

ax1.plot(days, visitors, marker='o')

ax1.grid()

plt.savefig(charts/'01_library.png', dpi=150)

#2

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

fig2, ax2 = plt.subplots()

bars = ax2.bar(courses, students)

ax2.set_title('Запись на факультативы')

ax2.set_xlabel('Факультатив')

ax2.set_ylabel('Студенты, чел.')

ax2.set_ylim(0, 40)

ax2.bar_label(bars)

plt.savefig(charts/'02_courses.png', dpi=150)

#3

travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

fig3, ax3 = plt.subplots()

ax3.set_title('Время на дорогу до университета')

ax3.set_xlabel('Время, мин')

ax3.set_ylabel('Число студентов')

ax3.hist(travel_minutes, bins=6)

ax3.grid(axis='y')

plt.savefig(charts/'03_travel_time.png', dpi=150)

#4

study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

fig4, ax4 = plt.subplots()

ax4.set_title('Время на дорогу до университета')

ax4.set_xlabel('Время, мин')

ax4.set_ylabel('Число студентов')

ax4.scatter(study_hours, test_score, s=70, alpha=0.7)

plt.savefig(charts/'04_study_score.png', dpi=150)

#5

fig, axes = plt.subplots(1, 2, figsize=(12, 4))

axes[0].set_title('Посещения библиотеки за неделю')

axes[0].set_xlabel('День недели')

axes[0].set_ylabel('Посетители, чел.')

axes[0].plot(days, visitors, marker='o')

axes[0].grid()

bars_axes = axes[1].bar(courses, students)

axes[1].set_title('Запись на факультативы')

axes[1].set_xlabel('Факультатив')

axes[1].set_ylabel('Студенты, чел.')

axes[1].set_ylim(0, 40)

axes[1].bar_label(bars_axes)

fig.suptitle('Данные студенческого кампуса')

plt.savefig(charts/'05_two_panels.png', dpi=150)

plt.show()

