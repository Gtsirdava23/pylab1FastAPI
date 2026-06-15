from datetime import datetime
from pathlib import Path

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.routes.pages import STUDENT_PROFILE, router as pages_router

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(
    title="Student Card Lab",
    description=(
        "Навчальний веб-додаток на FastAPI: сайт-візитка студента з HTML-шаблонами, "
        "POST-формою, валідацією та статичними файлами."
    ),
    version="1.0.0",
    contact={
        "name": "Гиоргі, КН-723",
    },
    openapi_tags=[
        {"name": "Pages", "description": "HTML-сторінки навчального веб-додатка."},
        {"name": "Forms", "description": "Надсилання та обробка POST-форми побажання."},
    ],
)

app.state.templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")
app.include_router(pages_router)


def render_error_page(
    request: Request,
    status_code: int,
    title: str,
    detail: str,
):
    context = {
        "request": request,
        "page_title": title,
        "student": STUDENT_PROFILE,
        "current_year": datetime.now().year,
        "status_code": status_code,
        "title": title,
        "detail": detail,
    }
    return request.app.state.templates.TemplateResponse(
        request,
        "error.html",
        context,
        status_code=status_code,
    )


@app.exception_handler(StarletteHTTPException)
async def starlette_http_exception_handler(request: Request, exc: StarletteHTTPException):
    if exc.status_code == status.HTTP_404_NOT_FOUND:
        return render_error_page(
            request,
            status.HTTP_404_NOT_FOUND,
            "Сторінку не знайдено",
            "Запитана адреса відсутня. Скористайтеся навігацією або поверніться на головну сторінку.",
        )

    detail = exc.detail if isinstance(exc.detail, str) else "Під час обробки запиту виникла HTTP-помилка."
    return render_error_page(request, exc.status_code, "HTTP-помилка", detail)


@app.exception_handler(RequestValidationError)
async def request_validation_exception_handler(request: Request, exc: RequestValidationError):
    return render_error_page(
        request,
        status.HTTP_422_UNPROCESSABLE_ENTITY,
        "Помилка валідації",
        "Сервер отримав некоректні дані. Перевірте поля форми та повторіть спробу.",
    )


@app.exception_handler(Exception)
async def unexpected_exception_handler(request: Request, exc: Exception):
    return render_error_page(
        request,
        status.HTTP_500_INTERNAL_SERVER_ERROR,
        "Внутрішня помилка сервера",
        "Під час виконання запиту сталася неочікувана помилка. Спробуйте ще раз пізніше.",
    )
