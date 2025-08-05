from fastapi import FastAPI, Depends, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from typing import List
import os

from database import create_tables, get_db
from crud import (
    get_habit, get_habits, create_habit, update_habit, delete_habit,
    get_habit_record, get_habit_records, create_habit_record, 
    update_habit_record, delete_habit_record
)
from models import (
    Habit, HabitCreate, HabitUpdate,
    HabitRecord, HabitRecordCreate, HabitRecordUpdate,
    AnalysisResult
)
from analysis import analyze_habit

# 创建数据库表
create_tables()

# 创建FastAPI应用
app = FastAPI(title="习惯打卡应用", description="一个简单的习惯打卡应用，支持记录习惯和大模型分析")

# 挂载静态文件目录
app.mount("/static", StaticFiles(directory="static"), name="static")

# 健康检查端点
@app.get("/")
def read_root():
    # 返回静态文件index.html
    with open("static/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read(), status_code=200)

# API健康检查端点
@app.get("/api/")
def read_api_root():
    return {"message": "习惯打卡应用 API 正常运行"}


# 习惯相关路由
@app.get("/habits/", response_model=List[Habit])
def read_habits(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    habits = get_habits(db, skip=skip, limit=limit)
    return habits


@app.get("/habits/{habit_id}", response_model=Habit)
def read_habit(habit_id: int, db: Session = Depends(get_db)):
    db_habit = get_habit(db, habit_id=habit_id)
    if db_habit is None:
        raise HTTPException(status_code=404, detail="习惯未找到")
    return db_habit


@app.post("/habits/", response_model=Habit)
def create_habit_endpoint(habit: HabitCreate, db: Session = Depends(get_db)):
    return create_habit(db=db, habit=habit)


@app.put("/habits/{habit_id}", response_model=Habit)
def update_habit_endpoint(habit_id: int, habit: HabitUpdate, db: Session = Depends(get_db)):
    db_habit = update_habit(db=db, habit_id=habit_id, habit=habit)
    if db_habit is None:
        raise HTTPException(status_code=404, detail="习惯未找到")
    return db_habit


@app.delete("/habits/{habit_id}", response_model=Habit)
def delete_habit_endpoint(habit_id: int, db: Session = Depends(get_db)):
    db_habit = delete_habit(db=db, habit_id=habit_id)
    if db_habit is None:
        raise HTTPException(status_code=404, detail="习惯未找到")
    return db_habit


# 习惯记录相关路由
@app.get("/records/", response_model=List[HabitRecord])
def read_records(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    records = get_habit_records(db, skip=skip, limit=limit)
    return records


@app.get("/records/{record_id}", response_model=HabitRecord)
def read_record(record_id: int, db: Session = Depends(get_db)):
    db_record = get_habit_record(db, record_id=record_id)
    if db_record is None:
        raise HTTPException(status_code=404, detail="记录未找到")
    return db_record


@app.post("/records/", response_model=HabitRecord)
def create_record_endpoint(record: HabitRecordCreate, db: Session = Depends(get_db)):
    return create_habit_record(db=db, record=record)


@app.put("/records/{record_id}", response_model=HabitRecord)
def update_record_endpoint(record_id: int, record: HabitRecordUpdate, db: Session = Depends(get_db)):
    db_record = update_habit_record(db=db, record_id=record_id, record=record)
    if db_record is None:
        raise HTTPException(status_code=404, detail="记录未找到")
    return db_record


@app.delete("/records/{record_id}", response_model=HabitRecord)
def delete_record_endpoint(record_id: int, db: Session = Depends(get_db)):
    db_record = delete_habit_record(db=db, record_id=record_id)
    if db_record is None:
        raise HTTPException(status_code=404, detail="记录未找到")
    return db_record


# 获取特定习惯的所有记录
@app.get("/habits/{habit_id}/records", response_model=List[HabitRecord])
def read_habit_records(habit_id: int, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    records = get_habit_records(db, habit_id=habit_id, skip=skip, limit=limit)
    return records


# 大模型分析路由
@app.get("/habits/{habit_id}/analysis", response_model=AnalysisResult)
def analyze_habit_endpoint(habit_id: int, db: Session = Depends(get_db)):
    result = analyze_habit(habit_id, db)
    if result is None:
        raise HTTPException(status_code=404, detail="习惯未找到")
    return AnalysisResult(**result)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=80)
