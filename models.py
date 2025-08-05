from pydantic import BaseModel
from typing import Optional
from datetime import datetime


# 习惯模型
class HabitBase(BaseModel):
    name: str
    description: Optional[str] = None


class HabitCreate(HabitBase):
    pass


class HabitUpdate(HabitBase):
    pass


class Habit(HabitBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# 习惯记录模型
class HabitRecordBase(BaseModel):
    habit_id: int
    completed: bool = False
    note: Optional[str] = None


class HabitRecordCreate(HabitRecordBase):
    pass


class HabitRecordUpdate(HabitRecordBase):
    pass


class HabitRecord(HabitRecordBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# 大模型分析结果模型
class AnalysisResult(BaseModel):
    habit_id: int
    analysis: str
    recommendations: str
