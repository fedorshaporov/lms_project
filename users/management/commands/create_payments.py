import random
from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from users.models import User, Payment
from lms.models import Course, Lesson


class Command(BaseCommand):
    help = "Создаёт тестовые платежи"

    def handle(self, *args, **options):
        user = User.objects.first()
        if not user:
            self.stdout.write(self.style.ERROR("Сначала создайте пользователя"))
            return

        courses = Course.objects.all()
        lessons = Lesson.objects.all()
        methods = ["cash", "transfer"]

        Payment.objects.all().delete()

        for i in range(5):
            is_course_payment = random.choice([True, False])
            payment = Payment.objects.create(
                user=user,
                payment_date=timezone.now() - timedelta(days=i * 3),
                amount=random.randint(500, 5000),
                payment_method=random.choice(methods),
                paid_course=random.choice(courses) if is_course_payment and courses else None,
                paid_lesson=random.choice(lessons) if not is_course_payment and lessons else None,
            )
            self.stdout.write(self.style.SUCCESS(f"Создан платеж №{payment.pk}"))

        self.stdout.write(self.style.SUCCESS("Готово"))
