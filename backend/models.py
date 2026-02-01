from sqlalchemy import Column, Integer, String, Numeric, DateTime, Date, ForeignKey, Boolean
from sqlalchemy.sql import func
from database import Base

# 사용자
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)

# 사용자의 한 달 주기
class BudgetCycle(Base):
    __tablename__ = "budget_cycles"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))

    # 시작일 및 종료일
    start_date = Column(Date)
    end_date = Column(Date)

    planned_income = Column(Numeric(12, 2)) # 이번 달 예상 수입
    target_spending_ratio = Column(Numeric(3, 2)) # 목표 소비 비율

    is_closed = Column(Boolean, default=False) # 정산 완료 여부
    surplus_amount = Column(Numeric(12, 2), default=0) # 최종 사치비용 적립

# 개별 지출/수입 내역
class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    cycle_id = Column(Integer, ForeignKey("budget_cycles.id"))

    amount = Column(Numeric(12, 2)) # 금액
    category = Column(String) # 식비, 교통 등
    description = Column(String) # 상세
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    is_luxury_spend = Column(Boolean, default=False) # 사치 비용에서 제외돼야하는 금액인지 여부