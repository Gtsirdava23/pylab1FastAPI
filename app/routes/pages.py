from datetime import datetime
from typing import Any

from fastapi import APIRouter, Form, Request, status
from fastapi.responses import HTMLResponse
from pydantic import ValidationError

from app.schemas.wish import WishSubmission

router = APIRouter()

STUDENT_PROFILE = {
    "name": "Гиоргі",
    "group": "КН-723",
    "specialty": "ІСТ",
    "study_year": "3 курс",
    "motto": "Навчальний FastAPI-проєкт у форматі акуратної студентської візитки.",
}

HOME_SUMMARY = [
    {"label": "Група", "value": "КН-723"},
    {"label": "Спеціальність", "value": "ІСТ"},
    {"label": "Рік навчання", "value": "3 курс"},
    {"label": "Технологія", "value": "FastAPI + Jinja2"},
]

LAB_FEATURES = [
    {
        "title": "Маршрутизація",
        "text": "Додаток містить окремі маршрути для головної сторінки, сторінки про студента та форми.",
    },
    {
        "title": "Шаблони Jinja2",
        "text": "Всі сторінки формуються через HTML-шаблони з передачею context із Python.",
    },
    {
        "title": "POST-форма",
        "text": "Користувач надсилає побажання студенту, а сервер обробляє дані та повертає результат.",
    },
]

ABOUT_DETAILS = {
    "goals": [
        "Поглибити практичні навички створення веб-додатків на Python.",
        "Навчитися будувати зрозумілу структуру FastAPI-проєкту.",
        "Закріпити роботу з HTML-шаблонами, формами та валідацією даних.",
    ],
    "skills": [
        "Python та базові алгоритмічні структури.",
        "Робота з FastAPI, маршрутизацією та шаблонами Jinja2.",
        "HTML/CSS для створення простого й охайного інтерфейсу.",
    ],
    "hobbies": [
        "Самостійне вивчення веб-розробки.",
        "Читання технічної літератури та виконання лабораторних робіт.",
        "Пошук практичних способів покращення власних навчальних проєктів.",
    ],
}

RELATION_OPTIONS = [
    {"value": "classmate", "label": "Одногрупник"},
    {"value": "teacher", "label": "Викладач"},
    {"value": "friend", "label": "Друг"},
    {"value": "guest", "label": "Гість сайту"},
]

RATING_OPTIONS = [1, 2, 3, 4, 5]

RELATION_LABELS = {item["value"]: item["label"] for item in RELATION_OPTIONS}
RATING_LABELS = {
    1: "стримана підтримка",
    2: "доброзичливий відгук",
    3: "хороше побажання",
    4: "сильна підтримка",
    5: "максимальна мотивація",
}


def render_page(
    request: Request,
    template_name: str,
    page_title: str,
    status_code: int = status.HTTP_200_OK,
    **context: Any,
):
    base_context = {
        "request": request,
        "page_title": page_title,
        "student": STUDENT_PROFILE,
        "current_year": datetime.now().year,
    }
    base_context.update(context)
    return request.app.state.templates.TemplateResponse(
        request,
        template_name,
        base_context,
        status_code=status_code,
    )


def empty_form_data() -> dict[str, str]:
    return {
        "visitor_name": "",
        "relation": "guest",
        "message": "",
        "rating": "5",
    }


def build_error_map(exc: ValidationError) -> dict[str, str]:
    labels = {
        "visitor_name": "Поле «Ім'я відвідувача»",
        "relation": "Поле «Хто ви для студента»",
        "message": "Поле «Побажання»",
        "rating": "Поле «Рівень підтримки»",
    }
    errors: dict[str, str] = {}
    for error in exc.errors():
        field_name = str(error["loc"][-1])
        errors[field_name] = f"{labels.get(field_name, field_name)}: {error['msg']}"
    return errors


@router.get(
    "/",
    response_class=HTMLResponse,
    name="home_page",
    tags=["Pages"],
    summary="Головна сторінка-візитка студента",
)
async def home_page(request: Request):
    return render_page(
        request,
        "index.html",
        "Головна сторінка",
        summary_items=HOME_SUMMARY,
        feature_cards=LAB_FEATURES,
    )


@router.get(
    "/about",
    response_class=HTMLResponse,
    name="about_page",
    tags=["Pages"],
    summary="Розширена інформація про студента",
)
async def about_page(request: Request):
    return render_page(
        request,
        "about.html",
        "Про студента",
        about=ABOUT_DETAILS,
    )


@router.get(
    "/wishes",
    response_class=HTMLResponse,
    name="wish_form",
    tags=["Forms"],
    summary="Форма побажання студенту",
)
async def wish_form(request: Request):
    return render_page(
        request,
        "wish_form.html",
        "Побажання студенту",
        relation_options=RELATION_OPTIONS,
        rating_options=RATING_OPTIONS,
        form_data=empty_form_data(),
        errors={},
    )


@router.post(
    "/wishes",
    response_class=HTMLResponse,
    name="submit_wish",
    tags=["Forms"],
    summary="Надсилання форми побажання",
)
async def submit_wish(
    request: Request,
    visitor_name: str = Form(""),
    relation: str = Form("guest"),
    message: str = Form(""),
    rating: str = Form("5"),
):
    form_data = {
        "visitor_name": visitor_name,
        "relation": relation,
        "message": message,
        "rating": rating,
    }

    try:
        wish = WishSubmission(**form_data)
    except ValidationError as exc:
        return render_page(
            request,
            "wish_form.html",
            "Побажання студенту",
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            relation_options=RELATION_OPTIONS,
            rating_options=RATING_OPTIONS,
            form_data=form_data,
            errors=build_error_map(exc),
        )

    return render_page(
        request,
        "wish_result.html",
        "Результат форми",
        wish=wish,
        relation_label=RELATION_LABELS[wish.relation],
        rating_label=RATING_LABELS[wish.rating],
        personalized_reply=(
            f"Дякуємо, {wish.visitor_name}! Ваше побажання успішно передано студенту "
            f"Гиоргі. Рівень підтримки оцінено як «{RATING_LABELS[wish.rating]}»."
        ),
    )
