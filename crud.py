from sqlalchemy.orm import Session
from database import Habit, HabitRecord
from models import HabitCreate, HabitUpdate, HabitRecordCreate, HabitRecordUpdate
from datetime import datetime


# 习惯相关的CRUD操作
def get_habit(db: Session, habit_id: int):
    return db.query(Habit).filter(Habit.id == habit_id).first()


def get_habits(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Habit).offset(skip).limit(limit).all()


def create_habit(db: Session, habit: HabitCreate):
    db_habit = Habit(name=habit.name, description=habit.description)
    db.add(db_habit)
    db.commit()
    db.refresh(db_habit)
    return db_habit


def update_habit(db: Session, habit_id: int, habit: HabitUpdate):
    db_habit = db.query(Habit).filter(Habit.id == habit_id).first()
    if db_habit:
        db_habit.name = habit.name
        db_habit.description = habit.description
        db_habit.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(db_habit)
    return db_habit


def delete_habit(db: Session, habit_id: int):
    db_habit = db.query(Habit).filter(Habit.id == habit_id).first()
    if db_habit:
        db.delete(db_habit)
        db.commit()
    return db_habit


# 习惯记录相关的CRUD操作
def get_habit_record(db: Session, record_id: int):
    return db.query(HabitRecord).filter(HabitRecord.id == record_id).first()


def get_habit_records(db: Session, habit_id: int, skip: int = 0, limit: int = 100):
    return db.query(HabitRecord).filter(HabitRecord.habit_id == habit_id).offset(skip).limit(limit).all()


def create_habit_record(db: Session, record: HabitRecordCreate):
    db_record = HabitRecord(
        habit_id=record.habit_id,
        completed=record.completed,
        note=record.note
    )
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record


def update_habit_record(db: Session, record_id: int, record: HabitRecordUpdate):
    db_record = db.query(HabitRecord).filter(HabitRecord.id == record_id).first()
    if db_record:
        db_record.completed = record.completed
        db_record.note = record.note
        db_record.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(db_record)
    return db_record


def delete_habit_record(db: Session, record_id: int):
    db_record = db.query(HabitRecord).filter(HabitRecord.id == record_id).first()
    if db_record:
        db.delete(db_record)
        db.commit()
    return db_record
