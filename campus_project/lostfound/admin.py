from django.contrib import admin
from .models import ItemCategory, CampusItem, ItemClaim

@admin.register(ItemCategory)
class ItemCategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')

@admin.register(CampusItem)
class CampusItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'post_type', 'category', 'user', 'status', 'incident_date')
    list_filter = ('post_type', 'status', 'category')
    search_fields = ('title', 'description', 'location_found')

@admin.register(ItemClaim)
class ItemClaimAdmin(admin.ModelAdmin):
    list_display = ('id', 'item', 'claimant', 'claim_status', 'created_at')
    list_filter = ('claim_status',)