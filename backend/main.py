import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from core.db import engine, Base
from core.logger import setup_logging
from api.orders_api import router as orders_router
from api.customers_api import router as customers_router
from api.stocks_api import router as stocks_router
from api.reports_api import router as reports_router
from api.settings_api import router as settings_router
from schema.common_schema import register_exception_handlers

load_dotenv()

# ---------- 日志配置 ----------
setup_logging()

app = FastAPI(
    title=os.getenv("APP_NAME", "订单管理系统"),
    version=os.getenv("APP_VERSION", "1.0.0"),
    debug=os.getenv("APP_DEBUG", "false").lower() == "true",
)

# ---------- 注册统一异常处理器 ----------
register_exception_handlers(app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(orders_router, prefix="/api/orders", tags=["Orders"])
app.include_router(customers_router, prefix="/api/customers", tags=["Customers"])
app.include_router(stocks_router, prefix="/api/stocks", tags=["Stocks"])
app.include_router(reports_router, prefix="/api/reports", tags=["Reports"])
app.include_router(settings_router, prefix="/api/settings", tags=["Settings"])


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {
        "name": os.getenv("APP_NAME"),
        "version": os.getenv("APP_VERSION"),
        "status": "running",
    }
