from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from project.models import Project


class Command(BaseCommand):
    help="Assign existing projects to their respective groups based on team_lead and team_member fields"

    def handle(self, *args, **kwargs):
        # groups = Group.objects.all()

        add_perm = Permission.objects.get(codename = "add_project")
        change_perm = Permission.objects.get(codename = "change_project")
        delete_perm = Permission.objects.get(codename="delete_project")
        view_perm = Permission.objects.get(codename="view_project")

        for group in Group.objects.all():
            self.stdout.write(f"Processing group: {group.name}")

            group.permissions.clear()

            name = group.name.lower().strip()

            if name == "manager":
                group.permissions.add(add_perm, change_perm, delete_perm, view_perm)

            elif name == "team_lead":
                group.permissions.add(view_perm)

            elif name == "member":
                group.permissions.add(view_perm)

            else:
                self.stdout.write("No matching role, skipped.")

        self.stdout.write(self.style.SUCCESS("Permissions assigned successfully"))