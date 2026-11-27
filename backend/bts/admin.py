from django.contrib import admin
from django.shortcuts import redirect
from django.urls import reverse

from .models import BtsPost, BtsHeadline

admin.site.register(BtsPost)


@admin.register(BtsHeadline)
class BtsHeadlineAdmin(admin.ModelAdmin):
    list_display = ("headline", "updated_at")
    readonly_fields = ("created_at", "updated_at")

    def has_add_permission(self, request):
        # Hide "Add" once a headline exists
        return not BtsHeadline.objects.exists()

    def has_delete_permission(self, request, obj=None):
        # Keep the one row; edit it instead of deleting
        return False

    def changelist_view(self, request, extra_context=None):
        # Skip the list page: go straight to the single row, or to "add" if none yet
        obj = BtsHeadline.objects.first()
        if obj:
            return redirect(reverse("admin:bts_btsheadline_change", args=[obj.pk]))
        return redirect(reverse("admin:bts_btsheadline_add"))
