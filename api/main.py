"""
main.py - จุดเริ่มต้นของ FastAPI Application

ไฟล์นี้เป็นหัวใจหลักของ API ทำหน้าที่:
1. สร้าง FastAPI application instance
2. กำหนดข้อมูล metadata ของ API (title, description, version)
3. รวม routers จากโมดูลต่างๆ เข้ามา
4. สร้าง health check endpoint เพื่อตรวจสอบสถานะ API
"""

from fastapi import FastAPI

from app.api.routes import tokenize

# สร้าง FastAPI application instance พร้อมกำหนดข้อมูลพื้นฐาน
app = FastAPI(
    title="ICU Tokenizer API",
    description="API สำหรับแยกคำโดยใช้ ICU Tokenizer ผ่าน OpenSearch",
    version="1.0.0",
    docs_url="/",
    redoc_url="/redoc",
)

# รวม router จากโมดูล tokenize เข้ามาใน application
app.include_router(tokenize.router)


@app.get("/health", tags=["Health"])
async def health():
    """
    Health Check Endpoint

    ใช้สำหรับตรวจสอบว่า API ทำงานปกติหรือไม่

    Returns:
        dict: สถานะการทำงานของ API
    """
    return {"status": "ok", "message": "ICU Tokenizer API is running"}
