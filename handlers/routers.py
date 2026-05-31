from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup,KeyboardButton
from aiogram.fsm.context import FSMContext

from charts.line_chart import Line_Chart, get_chart_png
from aiogram.types import BufferedInputFile




router = Router()


def get_reply_keyboard_button():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="1"),KeyboardButton(text="2")], [KeyboardButton(text="3"), KeyboardButton(text="4")]]
    )
    return keyboard

@router.message(Command("start"))
async def start(message:Message):
    await message.answer("Привет, я бот, который умеет строить графики, преобразовывать PDF в WORD.\n\n Набери /chart и я помогу тебе построить нужный тебе график!")


@router.message(Command("chart"))
async def start(message:Message):
    await message.answer("Выбери тип диграммы:\n1 - Простой линейный график\n2 - Столбчатая диаграмма\n3 - Круговая диаграмма", reply_markup=get_reply_keyboard_button())


@router.message(F.text.in_({"1", "2", "3", "4"}))
async def handle_chart_selection(message: Message, state:FSMContext):
    selection = message.text
    
    if selection == "1":
        await message.answer("Вы выбрали: Простой линейный график\n📈 Давайте построим линейный график!\n\nТеперь введите значения x через пробел, к примеру: 1 2 3 4 5 6")
        await state.set_state(Line_Chart.x)
        
    elif selection == "2":
        await message.answer("Вы выбрали: Столбчатая диаграмма\n📊 Давайте построим столбчатую диаграмму!")
        # Здесь будет логика построения столбчатой диаграммы
    elif selection == "3":
        await message.answer("Вы выбрали: Круговая диаграмма\n🥧 Давайте построим круговую диаграмму!")
        # Здесь будет логика построения круговой диаграммы
    elif selection == "4": 
        await message.answer("Вы выбрали:построение графика по математической формуле")
        # Здесь будет логика для опции 4


@router.message(Line_Chart.x, F.text)
async def handle_chart_selection(message:Message, state:FSMContext):
    await state.update_data(x=message.text)
    await message.answer("Отлично, теперь введите значения y:")
    await state.set_state(Line_Chart.y)

@router.message(Line_Chart.y, F.text)
async def handle_chart_selection(message:Message, state:FSMContext):
    await state.update_data(y=message.text)
    await message.answer("Отлично, теперь введите название графика:")
    await state.set_state(Line_Chart.title)

@router.message(Line_Chart.title, F.text)
async def handle_chart_selection(message:Message, state:FSMContext):
    await state.update_data(title=message.text)
    data = await state.get_data()
    x = [float(c) for c in data["x"].split(" ")]
    y = [float(c) for c in data["y"].split(" ")]
    if len(x) != len(y):
            await message.answer(
                f"❌ Ошибка: массивы разной длины!\n"
                f"В оси X: {len(x)} чисел.\n"
                f"В оси Y: {len(y)} чисел.\n"
                f"Пожалуйста, начните заново."
            )
            await state.clear() # Сбрасываем FSM, чтобы бот не застрял в ошибке
            return
    buffer = get_chart_png(x, y, data["title"])
    photo = BufferedInputFile(buffer.getvalue(), filename="plot.png")
    await message.answer_photo(photo=photo, caption="Вот, что у меня получилось!")
    await state.clear()
