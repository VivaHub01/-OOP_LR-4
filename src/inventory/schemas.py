from pydantic import BaseModel
from enum import Enum


class ProductCategory(str, Enum):
    # Электроника
    SMARTPHONES = "smartphones"
    LAPTOPS = "laptops"
    TV = "tv"
    AUDIO = "audio"
    CAMERAS = "cameras"
    GAMING = "gaming"
    
    # Одежда
    MEN_CLOTHING = "men_clothing"
    WOMEN_CLOTHING = "women_clothing"
    SHOES = "shoes"
    ACCESSORIES = "accessories"
    
    # Дом и кухня
    KITCHEN = "kitchen"
    BEDDING = "bedding"
    DECOR = "decor"
    FURNITURE = "furniture"
    
    # Продукты
    GROCERIES = "groceries"
    BEVERAGES = "beverages"
    SNACKS = "snacks"
    FROZEN_FOOD = "frozen_food"
    
    # Красота и здоровье
    COSMETICS = "cosmetics"
    SKINCARE = "skincare"
    HAIRCARE = "haircare"
    VITAMINS = "vitamins"
    
    # Спорт
    FITNESS = "fitness"
    OUTDOOR = "outdoor"
    TEAM_SPORTS = "team_sports"
    
    # Книги
    FICTION = "fiction"
    NON_FICTION = "non_fiction"
    EDUCATIONAL = "educational"
    CHILDREN_BOOKS = "children_books"
    
    # Другое
    TOYS = "toys"
    OFFICE = "office"
    AUTOMOTIVE = "automotive"
    PET_SUPPLIES = "pet_supplies"
