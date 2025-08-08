from django.db import models

# Create your models here.

class Task(models.Model):
    PRIORITY_CHOICES = [
        (1, '低'),
        (2, '中'),
        (3, '高'),
    ]

    title = models.CharField(verbose_name="タスク名", max_length=280)
    description = models.TextField(verbose_name="詳細", null=True, blank=True)
    complete = models.BooleanField(verbose_name="完了フラグ", default=False)
    start_date = models.DateTimeField(verbose_name="開始日", null=True, blank=True)
    end_date = models.DateTimeField(verbose_name="終了日", null=True, blank=True)
    priority = models.IntegerField(choices=PRIORITY_CHOICES, default=2)

    class Meta:
        db_table = 'tasks'

    def __str__(self):
        return self.title