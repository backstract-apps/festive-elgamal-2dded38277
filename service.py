from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_meal_plans(db: Session):

    query = db.query(models.MealPlans)

    meal_plans_all = query.all()
    meal_plans_all = (
        [new_data.to_dict() for new_data in meal_plans_all]
        if meal_plans_all
        else meal_plans_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_all": meal_plans_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_allergens(db: Session):

    query = db.query(models.Allergens)

    allergens_all = query.all()
    allergens_all = (
        [new_data.to_dict() for new_data in allergens_all]
        if allergens_all
        else allergens_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"allergens_all": allergens_all},
    }
    return res


async def get_food_items(db: Session):

    query = db.query(models.FoodItems)

    food_items_all = query.all()
    food_items_all = (
        [new_data.to_dict() for new_data in food_items_all]
        if food_items_all
        else food_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_all": food_items_all},
    }
    return res


async def get_user_metrics(db: Session):

    query = db.query(models.UserMetrics)

    user_metrics_all = query.all()
    user_metrics_all = (
        [new_data.to_dict() for new_data in user_metrics_all]
        if user_metrics_all
        else user_metrics_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_metrics_all": user_metrics_all},
    }
    return res


async def put_allergens_id(db: Session, raw_data: schemas.PutAllergensId):
    id: int = raw_data.id
    name: str = raw_data.name
    is_common_restriction: int = raw_data.is_common_restriction
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Allergens)
    query = query.filter(and_(models.Allergens.id == id))
    allergens_edited_record = query.first()

    if allergens_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "is_common_restriction": is_common_restriction,
        }.items():
            setattr(allergens_edited_record, key, value)

        db.commit()
        db.refresh(allergens_edited_record)

        allergens_edited_record = (
            allergens_edited_record.to_dict()
            if hasattr(allergens_edited_record, "to_dict")
            else vars(allergens_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"allergens_edited_record": allergens_edited_record},
    }
    return res


async def delete_allergens_id(db: Session, id: int):

    query = db.query(models.Allergens)
    query = query.filter(and_(models.Allergens.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        allergens_deleted = record_to_delete.to_dict()
    else:
        allergens_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"allergens_deleted": allergens_deleted},
    }
    return res


async def get_plan_food_items(db: Session):

    query = db.query(models.PlanFoodItems)

    plan_food_items_all = query.all()
    plan_food_items_all = (
        [new_data.to_dict() for new_data in plan_food_items_all]
        if plan_food_items_all
        else plan_food_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"plan_food_items_all": plan_food_items_all},
    }
    return res


async def put_meal_plans_id(db: Session, raw_data: schemas.PutMealPlansId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    target_calories: int = raw_data.target_calories
    diet_type: str = raw_data.diet_type
    is_template: int = raw_data.is_template
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))
    meal_plans_edited_record = query.first()

    if meal_plans_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "diet_type": diet_type,
            "created_at": created_at,
            "is_template": is_template,
            "target_calories": target_calories,
        }.items():
            setattr(meal_plans_edited_record, key, value)

        db.commit()
        db.refresh(meal_plans_edited_record)

        meal_plans_edited_record = (
            meal_plans_edited_record.to_dict()
            if hasattr(meal_plans_edited_record, "to_dict")
            else vars(meal_plans_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_edited_record": meal_plans_edited_record},
    }
    return res


async def delete_meal_plans_id(db: Session, id: int):

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        meal_plans_deleted = record_to_delete.to_dict()
    else:
        meal_plans_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_deleted": meal_plans_deleted},
    }
    return res


async def post_plan_food_items(db: Session, raw_data: schemas.PostPlanFoodItems):
    meal_plan_id: int = raw_data.meal_plan_id
    food_item_id: int = raw_data.food_item_id
    day_of_plan: int = raw_data.day_of_plan
    meal_type: str = raw_data.meal_type
    quantity_g: float = raw_data.quantity_g

    record_to_be_added = {
        "meal_type": meal_type,
        "quantity_g": quantity_g,
        "day_of_plan": day_of_plan,
        "food_item_id": food_item_id,
        "meal_plan_id": meal_plan_id,
    }
    new_plan_food_items = models.PlanFoodItems(**record_to_be_added)
    db.add(new_plan_food_items)
    db.commit()
    db.refresh(new_plan_food_items)
    plan_food_items_inserted_record = new_plan_food_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"plan_food_items_inserted_record": plan_food_items_inserted_record},
    }
    return res


async def put_plan_food_items_meal_plan_id(
    db: Session, raw_data: schemas.PutPlanFoodItemsMealPlanId
):
    meal_plan_id: int = raw_data.meal_plan_id
    food_item_id: int = raw_data.food_item_id
    day_of_plan: int = raw_data.day_of_plan
    meal_type: str = raw_data.meal_type
    quantity_g: float = raw_data.quantity_g

    query = db.query(models.PlanFoodItems)
    query = query.filter(and_(models.PlanFoodItems.meal_plan_id == meal_plan_id))
    plan_food_items_edited_record = query.first()

    if plan_food_items_edited_record:
        for key, value in {
            "meal_type": meal_type,
            "quantity_g": quantity_g,
            "day_of_plan": day_of_plan,
            "food_item_id": food_item_id,
            "meal_plan_id": meal_plan_id,
        }.items():
            setattr(plan_food_items_edited_record, key, value)

        db.commit()
        db.refresh(plan_food_items_edited_record)

        plan_food_items_edited_record = (
            plan_food_items_edited_record.to_dict()
            if hasattr(plan_food_items_edited_record, "to_dict")
            else vars(plan_food_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"plan_food_items_edited_record": plan_food_items_edited_record},
    }
    return res


async def delete_plan_food_items_meal_plan_id(db: Session, meal_plan_id: int):

    query = db.query(models.PlanFoodItems)
    query = query.filter(and_(models.PlanFoodItems.meal_plan_id == meal_plan_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        plan_food_items_deleted = record_to_delete.to_dict()
    else:
        plan_food_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"plan_food_items_deleted": plan_food_items_deleted},
    }
    return res


async def put_food_item_allergens_food_item_id(
    db: Session, raw_data: schemas.PutFoodItemAllergensFoodItemId
):
    food_item_id: int = raw_data.food_item_id
    allergen_id: int = raw_data.allergen_id

    query = db.query(models.FoodItemAllergens)
    query = query.filter(and_(models.FoodItemAllergens.food_item_id == food_item_id))
    food_item_allergens_edited_record = query.first()

    if food_item_allergens_edited_record:
        for key, value in {
            "allergen_id": allergen_id,
            "food_item_id": food_item_id,
        }.items():
            setattr(food_item_allergens_edited_record, key, value)

        db.commit()
        db.refresh(food_item_allergens_edited_record)

        food_item_allergens_edited_record = (
            food_item_allergens_edited_record.to_dict()
            if hasattr(food_item_allergens_edited_record, "to_dict")
            else vars(food_item_allergens_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "food_item_allergens_edited_record": food_item_allergens_edited_record
        },
    }
    return res


async def delete_food_item_allergens_food_item_id(db: Session, food_item_id: int):

    query = db.query(models.FoodItemAllergens)
    query = query.filter(and_(models.FoodItemAllergens.food_item_id == food_item_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        food_item_allergens_deleted = record_to_delete.to_dict()
    else:
        food_item_allergens_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_item_allergens_deleted": food_item_allergens_deleted},
    }
    return res


async def get_food_item_allergens(db: Session):

    query = db.query(models.FoodItemAllergens)

    food_item_allergens_all = query.all()
    food_item_allergens_all = (
        [new_data.to_dict() for new_data in food_item_allergens_all]
        if food_item_allergens_all
        else food_item_allergens_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_item_allergens_all": food_item_allergens_all},
    }
    return res


async def post_user_metrics(db: Session, raw_data: schemas.PostUserMetrics):
    user_id: int = raw_data.user_id
    logged_date: datetime.date = convert_to_datetime(raw_data.logged_date)
    weight_kg: float = raw_data.weight_kg
    water_ml: int = raw_data.water_ml
    is_manual_entry: int = raw_data.is_manual_entry
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "water_ml": water_ml,
        "weight_kg": weight_kg,
        "created_at": created_at,
        "logged_date": logged_date,
        "is_manual_entry": is_manual_entry,
    }
    new_user_metrics = models.UserMetrics(**record_to_be_added)
    db.add(new_user_metrics)
    db.commit()
    db.refresh(new_user_metrics)
    user_metrics_inserted_record = new_user_metrics.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_metrics_inserted_record": user_metrics_inserted_record},
    }
    return res


async def put_user_metrics_id(db: Session, raw_data: schemas.PutUserMetricsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    logged_date: datetime.date = convert_to_datetime(raw_data.logged_date)
    weight_kg: float = raw_data.weight_kg
    water_ml: int = raw_data.water_ml
    is_manual_entry: int = raw_data.is_manual_entry
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.UserMetrics)
    query = query.filter(and_(models.UserMetrics.id == id))
    user_metrics_edited_record = query.first()

    if user_metrics_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "water_ml": water_ml,
            "weight_kg": weight_kg,
            "created_at": created_at,
            "logged_date": logged_date,
            "is_manual_entry": is_manual_entry,
        }.items():
            setattr(user_metrics_edited_record, key, value)

        db.commit()
        db.refresh(user_metrics_edited_record)

        user_metrics_edited_record = (
            user_metrics_edited_record.to_dict()
            if hasattr(user_metrics_edited_record, "to_dict")
            else vars(user_metrics_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_metrics_edited_record": user_metrics_edited_record},
    }
    return res


async def delete_user_metrics_id(db: Session, id: int):

    query = db.query(models.UserMetrics)
    query = query.filter(and_(models.UserMetrics.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_metrics_deleted = record_to_delete.to_dict()
    else:
        user_metrics_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_metrics_deleted": user_metrics_deleted},
    }
    return res


async def get_log_entries(db: Session):

    query = db.query(models.LogEntries)

    log_entries_all = query.all()
    log_entries_all = (
        [new_data.to_dict() for new_data in log_entries_all]
        if log_entries_all
        else log_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_all": log_entries_all},
    }
    return res


async def put_food_items_id(db: Session, raw_data: schemas.PutFoodItemsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    brand: str = raw_data.brand
    serving_size_g: float = raw_data.serving_size_g
    calories: int = raw_data.calories
    protein_g: float = raw_data.protein_g
    fat_g: float = raw_data.fat_g
    carbs_g: float = raw_data.carbs_g
    is_custom: int = raw_data.is_custom

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))
    food_items_edited_record = query.first()

    if food_items_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "brand": brand,
            "fat_g": fat_g,
            "carbs_g": carbs_g,
            "user_id": user_id,
            "calories": calories,
            "is_custom": is_custom,
            "protein_g": protein_g,
            "serving_size_g": serving_size_g,
        }.items():
            setattr(food_items_edited_record, key, value)

        db.commit()
        db.refresh(food_items_edited_record)

        food_items_edited_record = (
            food_items_edited_record.to_dict()
            if hasattr(food_items_edited_record, "to_dict")
            else vars(food_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_edited_record": food_items_edited_record},
    }
    return res


async def delete_food_items_id(db: Session, id: int):

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        food_items_deleted = record_to_delete.to_dict()
    else:
        food_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_deleted": food_items_deleted},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_log_entries_id(db: Session, raw_data: schemas.PutLogEntriesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    food_item_id: int = raw_data.food_item_id
    log_date: datetime.date = convert_to_datetime(raw_data.log_date)
    meal_type: str = raw_data.meal_type
    quantity_logged: float = raw_data.quantity_logged
    unit_logged: str = raw_data.unit_logged
    calories_consumed: int = raw_data.calories_consumed
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.LogEntries)
    query = query.filter(and_(models.LogEntries.id == id))
    log_entries_edited_record = query.first()

    if log_entries_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "log_date": log_date,
            "meal_type": meal_type,
            "created_at": created_at,
            "unit_logged": unit_logged,
            "food_item_id": food_item_id,
            "quantity_logged": quantity_logged,
            "calories_consumed": calories_consumed,
        }.items():
            setattr(log_entries_edited_record, key, value)

        db.commit()
        db.refresh(log_entries_edited_record)

        log_entries_edited_record = (
            log_entries_edited_record.to_dict()
            if hasattr(log_entries_edited_record, "to_dict")
            else vars(log_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_edited_record": log_entries_edited_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    current_weight_kg: float = raw_data.current_weight_kg
    height_cm: float = raw_data.height_cm
    daily_calorie_target: int = raw_data.daily_calorie_target
    protein_target_g: int = raw_data.protein_target_g
    is_premium: int = raw_data.is_premium
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "height_cm": height_cm,
        "created_at": created_at,
        "is_premium": is_premium,
        "password_hash": password_hash,
        "protein_target_g": protein_target_g,
        "current_weight_kg": current_weight_kg,
        "daily_calorie_target": daily_calorie_target,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    current_weight_kg: float = raw_data.current_weight_kg
    height_cm: float = raw_data.height_cm
    daily_calorie_target: int = raw_data.daily_calorie_target
    protein_target_g: int = raw_data.protein_target_g
    is_premium: int = raw_data.is_premium
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "height_cm": height_cm,
            "created_at": created_at,
            "is_premium": is_premium,
            "password_hash": password_hash,
            "protein_target_g": protein_target_g,
            "current_weight_kg": current_weight_kg,
            "daily_calorie_target": daily_calorie_target,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_food_item_allergens_food_item_id(db: Session, food_item_id: int):

    query = db.query(models.FoodItemAllergens)
    query = query.filter(and_(models.FoodItemAllergens.food_item_id == food_item_id))

    food_item_allergens_one = query.first()

    food_item_allergens_one = (
        (
            food_item_allergens_one.to_dict()
            if hasattr(food_item_allergens_one, "to_dict")
            else vars(food_item_allergens_one)
        )
        if food_item_allergens_one
        else food_item_allergens_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_item_allergens_one": food_item_allergens_one},
    }
    return res


async def post_meal_plans(db: Session, raw_data: schemas.PostMealPlans):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    target_calories: int = raw_data.target_calories
    diet_type: str = raw_data.diet_type
    is_template: int = raw_data.is_template
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "diet_type": diet_type,
        "created_at": created_at,
        "is_template": is_template,
        "target_calories": target_calories,
    }
    new_meal_plans = models.MealPlans(**record_to_be_added)
    db.add(new_meal_plans)
    db.commit()
    db.refresh(new_meal_plans)
    meal_plans_inserted_record = new_meal_plans.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_inserted_record": meal_plans_inserted_record},
    }
    return res


async def get_meal_plans_id(db: Session, id: int):

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))

    meal_plans_one = query.first()

    meal_plans_one = (
        (
            meal_plans_one.to_dict()
            if hasattr(meal_plans_one, "to_dict")
            else vars(meal_plans_one)
        )
        if meal_plans_one
        else meal_plans_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_one": meal_plans_one},
    }
    return res


async def get_food_items_id(db: Session, id: int):

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))

    food_items_one = query.first()

    food_items_one = (
        (
            food_items_one.to_dict()
            if hasattr(food_items_one, "to_dict")
            else vars(food_items_one)
        )
        if food_items_one
        else food_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_one": food_items_one},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_plan_food_items_meal_plan_id(db: Session, meal_plan_id: int):

    query = db.query(models.PlanFoodItems)
    query = query.filter(and_(models.PlanFoodItems.meal_plan_id == meal_plan_id))

    plan_food_items_one = query.first()

    plan_food_items_one = (
        (
            plan_food_items_one.to_dict()
            if hasattr(plan_food_items_one, "to_dict")
            else vars(plan_food_items_one)
        )
        if plan_food_items_one
        else plan_food_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"plan_food_items_one": plan_food_items_one},
    }
    return res


async def post_food_item_allergens(
    db: Session, raw_data: schemas.PostFoodItemAllergens
):
    food_item_id: int = raw_data.food_item_id
    allergen_id: int = raw_data.allergen_id

    record_to_be_added = {"allergen_id": allergen_id, "food_item_id": food_item_id}
    new_food_item_allergens = models.FoodItemAllergens(**record_to_be_added)
    db.add(new_food_item_allergens)
    db.commit()
    db.refresh(new_food_item_allergens)
    food_item_allergens_inserted_record = new_food_item_allergens.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "food_item_allergens_inserted_record": food_item_allergens_inserted_record
        },
    }
    return res


async def post_allergens(db: Session, raw_data: schemas.PostAllergens):
    name: str = raw_data.name
    is_common_restriction: int = raw_data.is_common_restriction
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "is_common_restriction": is_common_restriction,
    }
    new_allergens = models.Allergens(**record_to_be_added)
    db.add(new_allergens)
    db.commit()
    db.refresh(new_allergens)
    allergens_inserted_record = new_allergens.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"allergens_inserted_record": allergens_inserted_record},
    }
    return res


async def delete_log_entries_id(db: Session, id: int):

    query = db.query(models.LogEntries)
    query = query.filter(and_(models.LogEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        log_entries_deleted = record_to_delete.to_dict()
    else:
        log_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_deleted": log_entries_deleted},
    }
    return res


async def get_log_entries_id(db: Session, id: int):

    query = db.query(models.LogEntries)
    query = query.filter(and_(models.LogEntries.id == id))

    log_entries_one = query.first()

    log_entries_one = (
        (
            log_entries_one.to_dict()
            if hasattr(log_entries_one, "to_dict")
            else vars(log_entries_one)
        )
        if log_entries_one
        else log_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_one": log_entries_one},
    }
    return res


async def post_log_entries(db: Session, raw_data: schemas.PostLogEntries):
    user_id: int = raw_data.user_id
    food_item_id: int = raw_data.food_item_id
    log_date: datetime.date = convert_to_datetime(raw_data.log_date)
    meal_type: str = raw_data.meal_type
    quantity_logged: float = raw_data.quantity_logged
    unit_logged: str = raw_data.unit_logged
    calories_consumed: int = raw_data.calories_consumed
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "log_date": log_date,
        "meal_type": meal_type,
        "created_at": created_at,
        "unit_logged": unit_logged,
        "food_item_id": food_item_id,
        "quantity_logged": quantity_logged,
        "calories_consumed": calories_consumed,
    }
    new_log_entries = models.LogEntries(**record_to_be_added)
    db.add(new_log_entries)
    db.commit()
    db.refresh(new_log_entries)
    log_entries_inserted_record = new_log_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_inserted_record": log_entries_inserted_record},
    }
    return res


async def get_allergens_id(db: Session, id: int):

    query = db.query(models.Allergens)
    query = query.filter(and_(models.Allergens.id == id))

    allergens_one = query.first()

    allergens_one = (
        (
            allergens_one.to_dict()
            if hasattr(allergens_one, "to_dict")
            else vars(allergens_one)
        )
        if allergens_one
        else allergens_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"allergens_one": allergens_one},
    }
    return res


async def post_food_items(db: Session, raw_data: schemas.PostFoodItems):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    brand: str = raw_data.brand
    serving_size_g: float = raw_data.serving_size_g
    calories: int = raw_data.calories
    protein_g: float = raw_data.protein_g
    fat_g: float = raw_data.fat_g
    carbs_g: float = raw_data.carbs_g
    is_custom: int = raw_data.is_custom

    record_to_be_added = {
        "name": name,
        "brand": brand,
        "fat_g": fat_g,
        "carbs_g": carbs_g,
        "user_id": user_id,
        "calories": calories,
        "is_custom": is_custom,
        "protein_g": protein_g,
        "serving_size_g": serving_size_g,
    }
    new_food_items = models.FoodItems(**record_to_be_added)
    db.add(new_food_items)
    db.commit()
    db.refresh(new_food_items)
    food_items_inserted_record = new_food_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_inserted_record": food_items_inserted_record},
    }
    return res


async def get_user_metrics_id(db: Session, id: int):

    query = db.query(models.UserMetrics)
    query = query.filter(and_(models.UserMetrics.id == id))

    user_metrics_one = query.first()

    user_metrics_one = (
        (
            user_metrics_one.to_dict()
            if hasattr(user_metrics_one, "to_dict")
            else vars(user_metrics_one)
        )
        if user_metrics_one
        else user_metrics_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_metrics_one": user_metrics_one},
    }
    return res
