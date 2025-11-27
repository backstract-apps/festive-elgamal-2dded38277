from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    current_weight_kg = Column(Float, primary_key=False )
    height_cm = Column(Float, primary_key=False )
    daily_calorie_target = Column(Integer, primary_key=False )
    protein_target_g = Column(Integer, primary_key=False )
    is_premium = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class FoodItems(Base):
    __tablename__ = 'food_items'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    brand = Column(String, primary_key=False )
    serving_size_g = Column(Float, primary_key=False )
    calories = Column(Integer, primary_key=False )
    protein_g = Column(Float, primary_key=False )
    fat_g = Column(Float, primary_key=False )
    carbs_g = Column(Float, primary_key=False )
    is_custom = Column(Integer, primary_key=False )


class LogEntries(Base):
    __tablename__ = 'log_entries'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    food_item_id = Column(Integer, primary_key=False )
    log_date = Column(Date, primary_key=False )
    meal_type = Column(String, primary_key=False )
    quantity_logged = Column(Float, primary_key=False )
    unit_logged = Column(String, primary_key=False )
    calories_consumed = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class UserMetrics(Base):
    __tablename__ = 'user_metrics'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    logged_date = Column(Date, primary_key=False )
    weight_kg = Column(Float, primary_key=False )
    water_ml = Column(Integer, primary_key=False )
    is_manual_entry = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class MealPlans(Base):
    __tablename__ = 'meal_plans'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    target_calories = Column(Integer, primary_key=False )
    diet_type = Column(String, primary_key=False )
    is_template = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class PlanFoodItems(Base):
    __tablename__ = 'plan_food_items'
    meal_plan_id = Column(Integer, primary_key=True )
    food_item_id = Column(Integer, primary_key=True )
    day_of_plan = Column(Integer, primary_key=False )
    meal_type = Column(String, primary_key=False )
    quantity_g = Column(Float, primary_key=False )


class Allergens(Base):
    __tablename__ = 'allergens'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    is_common_restriction = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class FoodItemAllergens(Base):
    __tablename__ = 'food_item_allergens'
    food_item_id = Column(Integer, primary_key=True )
    allergen_id = Column(Integer, primary_key=True )


