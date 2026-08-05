from django.core.management.base import BaseCommand
from django.core.management import call_command
from newsletters.models import MailingAttempt

class Command(BaseCommand):
    help = "Загружает результаты попыток рассылок или выгружает их в JSON"

    def add_arguments(self, parser):
        parser.add_argument(
            '--dump',
            action='store_true',
            help='Выгрузить попытки рассылок в JSON-файл'
        )
        parser.add_argument(
            '--output',
            type=str,
            default='mailing_attempts_fixture.json',
            help='Путь к файлу для выгрузки (по умолчанию mailing_attempts_fixture.json)'
        )

    def handle(self, *args, **options):
        if options['dump']:
            self.stdout.write('Выгрузка данных в JSON...')
            with open(options['output'], 'w', encoding='utf-8') as f:
                call_command('dumpdata', 'newsletters.MailingAttempt', indent=2, stdout=f)
            self.stdout.write(self.style.SUCCESS(f'Данные сохранены в {options["output"]}'))
        else:
            MailingAttempt.objects.all().delete()
            call_command('loaddata', 'mailing_attempts_fixture.json')
            self.stdout.write(self.style.SUCCESS('Данные успешно загружены из фикстуры'))