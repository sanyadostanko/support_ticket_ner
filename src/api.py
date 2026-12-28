import os
import csv
import io
from fastapi.responses import StreamingResponse
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request, Form
from fastapi.responses import FileResponse, RedirectResponse
from starlette.middleware.sessions import SessionMiddleware
from pydantic import BaseModel

from src.rubert_extractor import RuBERTExtractor
from src.database import (
    init_db,
    create_ticket,
    get_all_tickets,
    get_ticket_by_id,
    get_ticket_history,
    update_ticket_status,
    delete_ticket
)

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")
SECRET_KEY = os.getenv("SECRET_KEY")

if not ADMIN_USERNAME or not ADMIN_PASSWORD or not SECRET_KEY:
    raise RuntimeError("Не заданы настройки администратора в файле .env")


app = FastAPI(
    title="Система технической поддержки",
    description="Сервис регистрации и обработки обращений пользователей",
    version="2.0.0"
)

app.add_middleware(
    SessionMiddleware,
    secret_key=SECRET_KEY,
    session_cookie="support_session",
    max_age=3600,
    same_site="lax",
    https_only=False
)

# Загружаем модель RuBERT v3
extractor = RuBERTExtractor()

# Путь к HTML-файлу
BASE_DIR = Path(__file__).resolve().parent.parent
HTML_DIR = BASE_DIR / "templates"


# Создаём базу данных при запуске приложения
@app.on_event("startup")
def startup():
    init_db()


# Модель входящего обращения
class TicketRequest(BaseModel):
    text: str


# Модель изменения статуса
class StatusRequest(BaseModel):
    status: str

# Проверка авторизации администратора
def is_admin(request: Request):
    return request.session.get("admin") is True

@app.get("/login")
def login_page(request: Request):
    if is_admin(request):
        return RedirectResponse(url="/admin", status_code=303)

    return FileResponse(HTML_DIR / "login.html")

# Вход администратора
# Вход администратора
@app.post("/login")
def login(
    request: Request,
    username: str = Form(...),
    password: str = Form(...)
):
    from secrets import compare_digest

    username_correct = compare_digest(username, ADMIN_USERNAME)
    password_correct = compare_digest(password, ADMIN_PASSWORD)

    if not username_correct or not password_correct:
        raise HTTPException(
            status_code=401,
            detail="Неверный логин или пароль."
        )

    request.session.clear()
    request.session["admin"] = True

    return {
        "message": "Вход выполнен успешно."
    }


# Выход администратора
@app.post("/logout")
def logout(request: Request):
    request.session.clear()

    return {
        "message": "Выход выполнен успешно."
    }

# Главная страница
@app.get("/")
def home():
    return FileResponse(HTML_DIR / "index.html")

# Регистрация нового обращения
@app.post("/tickets")
def submit_ticket(ticket: TicketRequest):
    text = ticket.text.strip()

    if not text:
        raise HTTPException(
            status_code=400,
            detail="Текст обращения не может быть пустым."
        )

    # Извлекаем продукты и версии с помощью RuBERT
    result = extractor.extract(text)

    # Сохраняем обращение в базе данных
    ticket_id = create_ticket(
        text=text,
        products=result["product"],
        versions=result["version"]
    )

    return {
        "message": "Ваш запрос принят и будет обработан.",
        "ticket_id": ticket_id
    }

# Страница административной панели
@app.get("/admin")
def admin_panel(request: Request):
    if not is_admin(request):
        return RedirectResponse(url="/login", status_code=303)

    return FileResponse(HTML_DIR / "admin.html")


# Страница подробного просмотра обращения
@app.get("/admin/ticket/{ticket_id}")
def admin_ticket(ticket_id: int, request: Request):
    if not is_admin(request):
        return RedirectResponse(url="/login", status_code=303)

    return FileResponse(HTML_DIR / "ticket.html")


# Получение всех обращений
@app.get("/tickets")
def list_tickets(request: Request):
    if not is_admin(request):
        raise HTTPException(
            status_code=401,
            detail="Необходима авторизация администратора."
        )

    return get_all_tickets()

@app.get("/tickets/export")
def export_tickets(request: Request):
    if not is_admin(request):
        raise HTTPException(status_code=401, detail="Требуется авторизация.")

    tickets = get_all_tickets()

    output = io.StringIO(newline="")
    writer = csv.writer(output, delimiter=";")

    writer.writerow([
        "Номер",
        "Текст обращения",
        "Продукты",
        "Версии",
        "Статус",
        "Дата создания"
    ])

    for ticket in tickets:
        writer.writerow([
            ticket["id"],
            ticket["text"],
            ticket["products"],
            ticket["versions"],
            ticket["status"],
            ticket["created_at"]
        ])

    csv_content = output.getvalue().encode("utf-8-sig")

    return StreamingResponse(
        iter([csv_content]),
        media_type="text/csv",
        headers={
            "Content-Disposition": "attachment; filename=tickets.csv"
        }
    )

# Получение подробной информации об обращении
@app.get("/tickets/{ticket_id}")
def ticket_details(ticket_id: int, request: Request):
    if not is_admin(request):
        raise HTTPException(
            status_code=401,
            detail="Необходима авторизация администратора."
        )

    ticket = get_ticket_by_id(ticket_id)

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Обращение не найдено."
        )

    return ticket


# Изменение статуса обращения
@app.patch("/tickets/{ticket_id}/status")
def change_ticket_status(
    ticket_id: int,
    request: StatusRequest,
    http_request: Request
):
    if not is_admin(http_request):
        raise HTTPException(
            status_code=401,
            detail="Необходима авторизация администратора."
        )

    allowed_statuses = ["Новое", "В работе", "Решено"]

    if request.status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail="Недопустимый статус обращения."
        )

    updated = update_ticket_status(
        ticket_id,
        request.status
    )

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Обращение не найдено."
        )

    return {
        "message": "Статус обращения успешно изменён."
    }

# Получение истории изменения статусов обращения
@app.get("/tickets/{ticket_id}/history")
def ticket_history(ticket_id: int, request: Request):
    if not is_admin(request):
        raise HTTPException(
            status_code=401,
            detail="Необходима авторизация."
        )

    ticket = get_ticket_by_id(ticket_id)

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Обращение не найдено."
        )

    return get_ticket_history(ticket_id)

# Удаление обращения
@app.delete("/tickets/{ticket_id}")
def remove_ticket(ticket_id: int, request: Request):
    if not is_admin(request):
        raise HTTPException(
            status_code=401,
            detail="Необходима авторизация администратора."
        )

    deleted = delete_ticket(ticket_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Обращение не найдено."
        )

    return {
        "message": "Обращение успешно удалено."
    }