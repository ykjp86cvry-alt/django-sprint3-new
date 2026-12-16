from django.contrib import admin

from .models import Category, Location, Post

admin.site.register(Category)
admin.site.register(Location)


class PostAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "text",
        "is_published",
        "author",
        "category",
        "location",
        "created_at",
        "pub_date",
    )
    list_editable = ("is_published", "category", "location")
    search_fields = ("title",)
    list_filter = ("is_published",)
    list_display_links = ("title",)


admin.site.register(Post, PostAdmin)
