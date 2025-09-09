# chicago_stories/urls.py

from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

# 导入所有三个视图
from episodes.views import home, episode_list, episode_detail

urlpatterns = [
    path('admin/', admin.site.urls),
    # 根URL ("/") 指向 home 视图 (静态首页)
    path('', home, name='home'),
    # 新增一个 "/episodes/" 路径，指向 episode_list 视图 (动态列表页)
    path('episodes/', episode_list, name='episode_list'),
    # 详情页URL保持不变
    path('episode/<slug:slug>/', episode_detail, name='episode_detail'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)