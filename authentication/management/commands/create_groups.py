from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group

class Command(BaseCommand):
    help = "Create default user groups: manager, team_lead, member"

    def handle(self, *args, **kwargs):
        groups = ["manager","team_lead","member"]

        created = 0

        for group_name in groups:
            group, was_created = Group.objects.get_or_create(name=group_name)

            if was_created:
                created += 1
                self.stdout.write(self.style.SUCCESS(f"Created group: {group_name}"))

            else:
                self.stdout.write(self.style.WARNING(f"Group name already exists: {group_name}"))

        if created == 0:
            self.stdout.write(self.style.NOTICE("No new groups were created"))
        else:
            self.stdout.write(self.style.SUCCESS("Finished creating groups."))