from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from tasks.models import Task

class Command(BaseCommand):
    help="Assign permissions on task to groups"

    def handle(self,*args,**kwargs):

        add_perm = Permission.objects.get(codename="add_task")
        change_perm = Permission.objects.get(codename="change_task")
        delete_perm = Permission.objects.get(codename="delete_task")
        view_perm = Permission.objects.get(codename="view_task")

        for group in Group.objects.all():
            self.stdout.write(f"Processing group: {group.name}")

            # group.permissions.clear()

            name = group.name.lower().strip()

            if name == "manager":
                group.permissions.add(add_perm,change_perm,delete_perm, view_perm)

            elif name=="team_lead":
                group.permissions.add(add_perm,change_perm,delete_perm,view_perm)

            elif name == "member":
                group.permissions.add(view_perm)

            else:
                self.stdout.write("No matching role, skipped")

        self.stdout.write(self.style.SUCCESS("Permissions assigned successfully"))