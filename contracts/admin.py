from django.contrib import admin
from .models import Project, Contract, Asset


# ---------- Inline برای Asset در Contract ----------
class AssetInline(admin.TabularInline):
    model = Asset
    extra = 1


# ---------- نمایش Project در admin ----------
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active')

    def has_delete_permission(self, request, obj=None):
        return False


# ---------- نمایش Contract در admin ----------
@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    list_display = ('name', 'project', 'is_active')
    inlines = [AssetInline]

    def has_delete_permission(self, request, obj=None):
        return False


# ---------- نمایش Asset در admin ----------
@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = ('name', 'contract', 'asset_type', 'is_active')
    list_filter = ('asset_type', 'is_active')

    def has_delete_permission(self, request, obj=None):
        return False