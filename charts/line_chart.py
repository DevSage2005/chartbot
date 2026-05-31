from aiogram.fsm.state import State, StatesGroup
import matplotlib.pyplot as plt
import io


class Line_Chart(StatesGroup):
    x = State()
    y = State()
    title = State()


def get_chart_png(X, Y, title):
    plt.plot(X, Y)
    plt.title(title)
    plt.xlabel("Ось X")
    plt.ylabel("Ось Y")
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', dpi=300, bbox_inches='tight')
    plt.close()
    return buffer



