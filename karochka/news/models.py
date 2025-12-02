from django.db import models

class NewsModel(models.Model):
    name = models.CharField(max_length=250)
    news_body = models.CharField(max_length=7000)
    

    class Meta:
        verbose_name = 'News'
        verbose_name_plural = 'Newses'

