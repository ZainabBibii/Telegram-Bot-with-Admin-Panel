import json
import logging
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import Command
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# Bot Token
bot = Bot(token="8030073741:AAFP2hXhRpK895WOVvrzSnk_9MsxP-bN8Eg")

# Creating the dispatcher
dp = Dispatcher()

# PostgreSQL database setup using SQLAlchemy
DATABASE_URL = os.getenv("os.getenv('DATABASE_URL', 'postgresql://postgres:kuLkFNDknBylOsEuMJtcwbZQNboYciaf@postgres.railway.internal:5432/railway')  # Replace with your actual DATABASE_URL or use local settings for testing")  # Set your DATABASE_URL in environment variables

engine = create_engine(DATABASE_URL)
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

# Define Category and Subcategory models
class Category(Base):
    __tablename__ = "categories"
    
    id = Column(Integer, primary_key=True)
    category = Column(String, nullable=False)
    subcategory = Column(String, nullable=False)
    subcategoryScript = Column(String, nullable=False)

# Create the table if it doesn't exist
Base.metadata.create_all(engine)

# Language selection keyboard function
def create_language_keyboard():
    return ReplyKeyboardMarkup(keyboard=[ 
        [KeyboardButton(text="English")],
        [KeyboardButton(text="Russian")],
    ], resize_keyboard=True, one_time_keyboard=True)

# Category selection keyboard function
def create_category_keyboard():
    # Get unique categories from the database
    categories = session.query(Category.category).distinct().all()
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=category[0])] for category in categories] +
                 [[KeyboardButton(text="Return")]],
        resize_keyboard=True, one_time_keyboard=False
    )

# Subcategory selection keyboard function
def create_subcategory_keyboard(category):
    # Get subcategories for the selected category from the database
    subcategories = session.query(Category.subcategory).filter_by(category=category).all()
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=subcategory[0])] for subcategory in subcategories] +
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
    await message.answer(greeting, reply_markup=create_category_keyboard())

# Category selection handler
@dp.message(lambda message: message.text in [item.category for item in session.query(Category).all()])
async def category_selected(message: types.Message):
    category = message.text
    language = "en"  # Default to English, modify if needed
    greeting = f"You selected {category}. Please choose a subcategory:" if language == "en" else f"Вы выбрали {category}. Пожалуйста, выберите подкатегорию:"
    await message.answer(greeting, reply_markup=create_subcategory_keyboard(category))

# Subcategory selection handler
@dp.message(lambda message: any(message.text in [item.subcategory for item in session.query(Category).all()] for item in session.query(Category).all()))
async def subcategory_selected(message: types.Message):
    subcategory = message.text
    greeting = f"You selected {subcategory}. Here is the information about the service."
    await message.answer(greeting)

# Return handler to go back to the category selection
@dp.message(lambda message: message.text == "Return")
async def return_to_category(message: types.Message):
    greeting = "Returning to main menu. Please select a category:"
    await message.answer(greeting, reply_markup=create_category_keyboard())

# Start bot polling
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
