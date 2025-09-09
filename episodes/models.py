# episodes/models.py

from django.db import models
from django.utils.text import slugify


class Episode(models.Model):
    # --- 现有字段 ---
    title = models.CharField(max_length=200, verbose_name="标题")
    description = models.TextField(verbose_name="简介 (用于首页卡片)")
    thumbnail = models.ImageField(upload_to='thumbnails/', verbose_name="封面图")
    order = models.PositiveIntegerField(default=0, verbose_name="排序（数字越小越靠前）")

    # --- 新增字段 ---
    # 'slug' 是一个用于URL的短标签, 例如 "慕迪的足迹" -> "mu-di-de-zu-ji"
    slug = models.SlugField(max_length=250, unique=True, blank=True, verbose_name="URL别名 (会自动生成)")

    # 用于嵌入视频的URL (例如来自YouTube或Vimeo的嵌入链接)
    video_embed_url = models.URLField(blank=True, null=True, verbose_name="视频嵌入URL",
                                      help_text="请粘贴视频分享中的'嵌入(Embed)'链接")

    # 长篇文章内容
    content = models.TextField(blank=True, verbose_name="详细内容")

    class Meta:
        verbose_name = "见证集"
        verbose_name_plural = verbose_name
        ordering = ['order', '-id']

    def __str__(self):
        return self.title

    # 覆盖save方法，以便在没有slug时自动根据标题生成
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)