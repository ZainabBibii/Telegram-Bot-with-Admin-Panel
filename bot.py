import json
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import Command
import asyncio
import os

# Bot Token
bot = Bot(token="8030073741:AAFP2hXhRpK895WOVvrzSnk_9MsxP-bN8Eg")

# Creating the dispatcher
dp = Dispatcher()

# Set up logging
logging.basicConfig(level=logging.INFO)

# Load categories and scripts from JSON with error handling
def load_data():
    data_file = "/tmp/data.json"
    if os.path.exists(data_file):
        try:
            with open(data_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            logging.error(f"Error decoding JSON from {data_file}")
            return []  # Return an empty list or handle accordingly
    else:
        logging.warning(f"{data_file} not found.")
        # Create an empty JSON file if it doesn't exist
        create_empty_data_file(data_file)
        return []

def create_empty_data_file(data_file):
    # Create a basic empty structure if the file doesn't exist
    empty_data = []
    with open(data_file, "w", encoding="utf-8") as f:
        json.dump(empty_data, f, indent=4)
    logging.info(f"Created empty {data_file}")

# Load data
data = load_data()

# Language selection keyboard function
def create_language_keyboard():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="English")],
        [KeyboardButton(text="Russian")],
    ], resize_keyboard=True, one_time_keyboard=True)

# Category selection keyboard function
def create_category_keyboard(datajson):
    categories = list(set(item["category"] for item in datajson))
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=category)] for category in categories] +
                 [[KeyboardButton(text="Return")]],
        resize_keyboard=True, one_time_keyboard=False
    )

# Subcategory selection keyboard function
def create_subcategory_keyboard(category, datajson, language="en"):
    subcategories = [item["subcategory"] for item in datajson if item["category"] == category]
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=subcategory)] for subcategory in subcategories] +
                 [[KeyboardButton(text="Return")]],
        resize_keyboard=True, one_time_keyboard=False
    )

# Command handler for /start
@dp.message(Command("start"))
async def welcome(message: types.Message):
    greeting = "Welcome! Please select a language / Добро пожаловать! Пожалуйста, выберите язык:"
    await message.answer(greeting, reply_markup=create_language_keyboard())

# Language selection handler
@dp.message(lambda message: message.text in ["English", "Russian"])
async def language_selected(message: types.Message):
    language = "en" if message.text == "English" else "ru"
    greeting = f"You selected {message.text}. Please select a category:" if language == "en" else f"Вы выбрали {message.text}. Пожалуйста, выберите категорию:"
    await message.answer(greeting, reply_markup=create_category_keyboard(data))

# Category selection handler
@dp.message(lambda message: message.text in [item["category"] for item in data])
async def category_selected(message: types.Message):
    category = message.text
    language = "en"  # Default to English, modify if needed
    greeting = f"You selected {category}. Please choose a subcategory:" if language == "en" else f"Вы выбрали {category}. Пожалуйста, выберите подкатегорию:"
    await message.answer(greeting, reply_markup=create_subcategory_keyboard(category, data, language))

# Subcategory selection handler
@dp.message(lambda message: any(message.text in [item["subcategory"] for item in data] for item in data))
async def subcategory_selected(message: types.Message):
    for item in data:
        if message.text == item["subcategory"]:
            subcategory = message.text
            greeting = f"You selected {subcategory}. Here is the information about the service."
            await message.answer(greeting)

# Return handler to go back to the category selection
@dp.message(lambda message: message.text == "Return")
async def return_to_category(message: types.Message):
    language = "en"  # Default language
    greeting = "Returning to main menu. Please select a category:"
    await message.answer(greeting, reply_markup=create_category_keyboard(data))

# Start bot polling
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
