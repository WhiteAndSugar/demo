import json

from langchain.chat_models import init_chat_model
from langchain.output_parsers import ResponseSchema, StructuredOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_openai import OpenAI
from sqlalchemy.orm import Session

from config import settings
from crud import get_habit_records
from database import get_db


# 初始化DeepSeek模型
def get_deepseek_model():
    # return OpenAI(
    #     api_key=settings.DEEPSEEK_API_KEY,
    #     base_url="https://api.deepseek.com",
    #     # model="deepseek-chat",
    #     temperature=0.7,
    # )
    llm = init_chat_model(model="deepseek-chat", model_provider="deepseek")
    return llm


# 生成分析提示模板
prompt_template = PromptTemplate.from_template(
    """
请分析用户习惯打卡记录并提供分析和建议：

{habit_name}
习惯描述：{habit_description}

打卡记录：
{records}

请提供以下信息：
1. 习惯完成情况分析
2. 完成趋势分析
3. 改进建议

请用中文回复，格式如下：
分析：
[你的分析内容]

建议：
[你的建议内容]
"""
)


def analyze_habit(habit_id: int, db: Session):
    # 获取习惯信息
    from crud import get_habit

    habit = get_habit(db, habit_id)
    if not habit:
        return None

    # 获取打卡记录
    records = get_habit_records(db, habit_id)

    # 格式化记录
    records_text = "\n".join(
        [
            f"日期: {record.created_at}, 完成: {'是' if record.completed else '否'}, 备注: {record.note or '无'}"
            for record in records
        ]
    )

    # 初始化模型
    llm = get_deepseek_model()

    # 创建分析链
    chain = prompt_template | llm

    # 执行分析
    result = chain.invoke(
        {
            "habit_name": habit.name,
            "habit_description": habit.description or "无描述",
            "records": records_text or "暂无记录",
        }
    )

    # 解析结果
    lines = result.content.split("\n")
    analysis = ""
    recommendations = ""
    current_section = ""

    for line in lines:
        if line.startswith("分析："):
            current_section = "analysis"
            analysis += line[3:] + "\n"
        elif line.startswith("建议："):
            current_section = "recommendations"
            recommendations += line[3:] + "\n"
        else:
            if current_section == "analysis":
                analysis += line + "\n"
            elif current_section == "recommendations":
                recommendations += line + "\n"

    return {
        "habit_id": habit_id,
        "analysis": analysis.strip(),
        "recommendations": recommendations.strip(),
    }
