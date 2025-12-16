from django.db import models

# Create your models here.


from django.db import models


class Weather(models.Model):
    # 日期：对应C1列，存储日期类型
    date = models.DateField('日期')

    # 天气状况：C2列是“白天/夜间”格式，拆分为两个字符字段
    day_condition = models.CharField('白天天气', max_length=20)
    night_condition = models.CharField('夜间天气', max_length=20)

    # 气温：C3列是“最高/最低”格式，拆分为两个整数字段（单位：℃）
    temp_high = models.IntegerField('最高气温')
    temp_low = models.IntegerField('最低气温')

    # 风力风向：C4列是“白天/夜间”格式，拆分为四个字段（风向+风力）
    day_wind_dir = models.CharField('白天风向', max_length=20)
    day_wind_power = models.CharField('白天风力', max_length=20)
    night_wind_dir = models.CharField('夜间风向', max_length=20)
    night_wind_power = models.CharField('夜间风力', max_length=20)

    def __str__(self):
        return f'{self.date} 天气记录'
