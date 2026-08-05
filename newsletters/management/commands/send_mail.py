from django.core.management.base import BaseCommand, CommandError
from newsletters.models import Mailing
from newsletters.views import send_mailing


class Command(BaseCommand):
    help = "Отправляет указанную рассылку вручную"

    def add_arguments(self, parser):
        parser.add_argument("mailing_id", type=int, help="ID рассылки для отправки")

    def handle(self, *args, **options):
        mailing_id = options["mailing_id"]

        try:
            mailing = Mailing.objects.get(pk=mailing_id)
        except Mailing.DoesNotExist:
            raise CommandError(f"Рассылка с ID {mailing_id} не найдена.")

        if mailing.status == "Завершена":
            self.stdout.write(
                self.style.WARNING(f"Рассылка #{mailing_id} уже завершена.")
            )
            return

        if mailing.status == "Запущена":
            self.stdout.write(f"Начинается отправка рассылки #{mailing_id}...")
            success_count, fail_count = send_mailing(mailing)

            mailing.update_status(save=True)

            self.stdout.write(
                self.style.SUCCESS(
                    f"Рассылка #{mailing_id} завершена. Успешно: {success_count}, неудачно: {fail_count}."
                )
            )
        else:
            self.stdout.write(
                self.style.SUCCESS(
                    f'Рассылка #{mailing_id} еще не начата, имеет статус "Создана".'
                )
            )

        return
