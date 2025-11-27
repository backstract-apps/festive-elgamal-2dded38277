from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_weight_kg: Optional[float]=None
    height_cm: Optional[float]=None
    daily_calorie_target: Optional[int]=None
    protein_target_g: Optional[int]=None
    is_premium: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_weight_kg: Optional[float]=None
    height_cm: Optional[float]=None
    daily_calorie_target: Optional[int]=None
    protein_target_g: Optional[int]=None
    is_premium: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class FoodItems(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    brand: Optional[str]=None
    serving_size_g: Optional[float]=None
    calories: Optional[int]=None
    protein_g: Optional[float]=None
    fat_g: Optional[float]=None
    carbs_g: Optional[float]=None
    is_custom: Optional[int]=None


class ReadFoodItems(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    brand: Optional[str]=None
    serving_size_g: Optional[float]=None
    calories: Optional[int]=None
    protein_g: Optional[float]=None
    fat_g: Optional[float]=None
    carbs_g: Optional[float]=None
    is_custom: Optional[int]=None
    class Config:
        from_attributes = True


class LogEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    log_date: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    quantity_logged: Optional[float]=None
    unit_logged: Optional[str]=None
    calories_consumed: Optional[int]=None
    created_at: Optional[Any]=None


class ReadLogEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    log_date: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    quantity_logged: Optional[float]=None
    unit_logged: Optional[str]=None
    calories_consumed: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class UserMetrics(BaseModel):
    user_id: Optional[int]=None
    logged_date: Optional[datetime.date]=None
    weight_kg: Optional[float]=None
    water_ml: Optional[int]=None
    is_manual_entry: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUserMetrics(BaseModel):
    user_id: Optional[int]=None
    logged_date: Optional[datetime.date]=None
    weight_kg: Optional[float]=None
    water_ml: Optional[int]=None
    is_manual_entry: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class MealPlans(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    target_calories: Optional[int]=None
    diet_type: Optional[str]=None
    is_template: Optional[int]=None
    created_at: Optional[Any]=None


class ReadMealPlans(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    target_calories: Optional[int]=None
    diet_type: Optional[str]=None
    is_template: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class PlanFoodItems(BaseModel):
    meal_plan_id: int
    food_item_id: int
    day_of_plan: Optional[int]=None
    meal_type: Optional[str]=None
    quantity_g: Optional[float]=None


class ReadPlanFoodItems(BaseModel):
    meal_plan_id: int
    food_item_id: int
    day_of_plan: Optional[int]=None
    meal_type: Optional[str]=None
    quantity_g: Optional[float]=None
    class Config:
        from_attributes = True


class Allergens(BaseModel):
    name: Optional[str]=None
    is_common_restriction: Optional[int]=None
    created_at: Optional[Any]=None


class ReadAllergens(BaseModel):
    name: Optional[str]=None
    is_common_restriction: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class FoodItemAllergens(BaseModel):
    food_item_id: int
    allergen_id: int


class ReadFoodItemAllergens(BaseModel):
    food_item_id: int
    allergen_id: int
    class Config:
        from_attributes = True




class PutAllergensId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    is_common_restriction: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealPlansId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    name: Optional[str]=None
    target_calories: Optional[int]=None
    diet_type: Optional[str]=None
    is_template: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlanFoodItems(BaseModel):
    meal_plan_id: Optional[int]=None
    food_item_id: Optional[int]=None
    day_of_plan: Optional[int]=None
    meal_type: Optional[str]=None
    quantity_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PutPlanFoodItemsMealPlanId(BaseModel):
    meal_plan_id: Optional[int]=None
    food_item_id: Optional[int]=None
    day_of_plan: Optional[int]=None
    meal_type: Optional[str]=None
    quantity_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PutFoodItemAllergensFoodItemId(BaseModel):
    food_item_id: Optional[int]=None
    allergen_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostUserMetrics(BaseModel):
    user_id: Optional[int]=None
    logged_date: Optional[Any]=None
    weight_kg: Optional[Any]=None
    water_ml: Optional[int]=None
    is_manual_entry: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserMetricsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    logged_date: Optional[Any]=None
    weight_kg: Optional[Any]=None
    water_ml: Optional[int]=None
    is_manual_entry: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutFoodItemsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    name: Optional[str]=None
    brand: Optional[str]=None
    serving_size_g: Optional[Any]=None
    calories: Optional[int]=None
    protein_g: Optional[Any]=None
    fat_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    is_custom: Optional[int]=None

    class Config:
        from_attributes = True



class PutLogEntriesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    log_date: Optional[Any]=None
    meal_type: Optional[str]=None
    quantity_logged: Optional[Any]=None
    unit_logged: Optional[str]=None
    calories_consumed: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_weight_kg: Optional[Any]=None
    height_cm: Optional[Any]=None
    daily_calorie_target: Optional[int]=None
    protein_target_g: Optional[int]=None
    is_premium: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_weight_kg: Optional[Any]=None
    height_cm: Optional[Any]=None
    daily_calorie_target: Optional[int]=None
    protein_target_g: Optional[int]=None
    is_premium: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostMealPlans(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    target_calories: Optional[int]=None
    diet_type: Optional[str]=None
    is_template: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoodItemAllergens(BaseModel):
    food_item_id: Optional[int]=None
    allergen_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostAllergens(BaseModel):
    name: Optional[str]=None
    is_common_restriction: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLogEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    log_date: Optional[Any]=None
    meal_type: Optional[str]=None
    quantity_logged: Optional[Any]=None
    unit_logged: Optional[str]=None
    calories_consumed: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoodItems(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    brand: Optional[str]=None
    serving_size_g: Optional[Any]=None
    calories: Optional[int]=None
    protein_g: Optional[Any]=None
    fat_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    is_custom: Optional[int]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteAllergensIdQueryParams(BaseModel):
    """Query parameter validation for delete_allergens_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlanFoodItemsMealPlanIdQueryParams(BaseModel):
    """Query parameter validation for delete_plan_food_items_meal_plan_id"""
    meal_plan_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteFoodItemAllergensFoodItemIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_item_allergens_food_item_id"""
    food_item_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteUserMetricsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_metrics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodItemAllergensFoodItemIdQueryParams(BaseModel):
    """Query parameter validation for get_food_item_allergens_food_item_id"""
    food_item_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPlanFoodItemsMealPlanIdQueryParams(BaseModel):
    """Query parameter validation for get_plan_food_items_meal_plan_id"""
    meal_plan_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAllergensIdQueryParams(BaseModel):
    """Query parameter validation for get_allergens_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserMetricsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_metrics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
