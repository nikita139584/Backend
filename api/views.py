from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from .serializers import ContactMessageSerializer


@api_view(["GET"])
@permission_classes([AllowAny])
def site_content(request):
    """Тексты главной страницы. Меняй их здесь под свой проект."""
    return Response({
        "brand": "forma.",
        "nav": [
            {"label": "Услуги", "href": "#services"},
            {"label": "О нас", "href": "#about"},
            {"label": "Контакты", "href": "#contact"},
        ],
        "hero": {
            "eyebrow": "НЕБОЛЬШАЯ СТУДИЯ · БОЛЬШИЕ ИДЕИ",
            "title": "Создаём цифровые\nвещи с характером.",
            "description": "Помогаем брендам выглядеть уверенно в интернете — от первой идеи до готового продукта.",
            "button": "Обсудить проект",
            "note": "Дизайн · Разработка · Стратегия",
        },
        "stats": [
            {"value": "24", "label": "проекта запущено"},
            {"value": "5+", "label": "лет в цифровой среде"},
            {"value": "100%", "label": "внимания к деталям"},
        ],
        "services": [
            {"number": "01", "title": "Стратегия", "description": "Разбираемся в задаче, находим сильную идею и превращаем её в понятный план."},
            {"number": "02", "title": "Дизайн", "description": "Создаём чистый, удобный и запоминающийся визуальный язык для вашего бренда."},
            {"number": "03", "title": "Разработка", "description": "Собираем быстрые адаптивные сайты, которыми приятно пользоваться и легко управлять."},
        ],
        "about": {
            "eyebrow": "КТО МЫ",
            "title": "Хорошая работа начинается с хорошего диалога.",
            "description": "Мы верим в простые решения сложных задач. Не усложняем ради эффекта, внимательно относимся к деталям и всегда держим в фокусе цель проекта.",
        },
        "contact": {
            "eyebrow": "ЕСТЬ ИДЕЯ?",
            "title": "Давайте сделаем её реальностью.",
            "description": "Расскажите немного о задаче — мы свяжемся с вами и обсудим следующие шаги.",
            "email": "hello@forma.studio",
        },
    })


@api_view(["POST"])
@permission_classes([AllowAny])
def create_contact_message(request):
    serializer = ContactMessageSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(
            {"detail": "Спасибо! Сообщение отправлено."},
            status=status.HTTP_201_CREATED,
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
