# episodes/admin.py

from django.contrib import admin
from .models import Episode

@admin.register(Episode)
class EpisodeAdmin(admin.ModelAdmin):
    # 在后台列表页显示的字段
    list_display = ('title', 'order', 'description')
    # 允许直接在列表页修改的字段
    list_editable = ('order',)
    # 添加搜索框，可以按标题和简介搜索
    search_fields = ('title', 'description')

    # 这是一个非常方便的功能: 当你在后台输入标题时, slug字段会自动填充
    prepopulated_fields = {'slug': ('title',)}