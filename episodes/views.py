# episodes/views.py

from django.shortcuts import render, get_object_or_404
from .models import Episode


# 视图1: 首页 (Home)
def home(request):
    # 原来的代码: all_episodes = Episode.objects.all()
    # 修改后的代码：在查询集后面加上 [:4]
    # 这会按照模型中 Meta.ordering 的排序规则，只获取排序最靠前的4条记录。
    latest_episodes = Episode.objects.all()[:4]

    context = {
        # 将获取到的4条数据传递给模板
        'episodes': latest_episodes
    }
    return render(request, 'index.html', context)


# 视图2: 全部见证集列表 (Episode List) - 无需改动
def episode_list(request):
    all_episodes = Episode.objects.all()
    context = {
        'episodes': all_episodes
    }
    return render(request, 'episode_list.html', context)


# 视图3: 详情页 (Episode Detail) - 无需改动
def episode_detail(request, slug):
    episode = get_object_or_404(Episode, slug=slug)
    context = {
        'episode': episode
    }
    return render(request, 'episode_detail.html', context)