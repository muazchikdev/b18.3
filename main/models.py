from django.db.models import Model
from django.db import models


# Create your models here.


class Student(Model):
    avatar = models.ImageField(verbose_name='аватарка', null=True, blank=True)
    first_name = models.CharField(max_length=300, verbose_name="Имя")
    last_name = models.CharField(max_length=200, verbose_name="Фамилия")
    age = models.IntegerField(verbose_name="Возраст", blank=True, null=True)
    phone_number = models.CharField(max_length=20, verbose_name="Номер тел:")
    parent_phone_number = models.CharField(max_length=20 ,verbose_name="Номер тел родителя", blank=True, null=True)
    group = models.ForeignKey("Group", on_delete=models.CASCADE, verbose_name='Группа')


    def save(self):
        self.full_clean()
        super().save()

    class Meta:
        verbose_name = "Cтудент"
        verbose_name_plural = "Cтуденты"

    def __str__(self):
        return f"{self.first_name} - {self.last_name}"
    

class Studentmark(models.Model):
    mark = models.PositiveBigIntegerField(verbose_name="Oценка учиников")
    student = models.ForeignKey(Student,on_delete= models.CASCADE,verbose_name="студент")


    def __str__(self):
        return f"{self.mark} - {self.mark}"
    
    class Meta:
        verbose_name = "Oценка учиников"
        verbose_name_plural = "Oценки учеников"


    
class Group(Model):
    name = models.CharField(max_length=100, verbose_name="Название группы")
    start_date = models.DateField(verbose_name="Дата начала")
    end_date = models.DateField(verbose_name="Дата окончания", blank=True, null=True)
    course = models.CharField(max_length=100, verbose_name="Название курса")
    students_count = models.IntegerField(verbose_name="Количество студентов")
    contract = models.FloatField(verbose_name="Сумма контракта", default=8000)
    mentor = models.ForeignKey("Teacher", on_delete=models.SET_NULL, verbose_name="Ментор",
                               null=True, blank=True, related_name="groups")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Группа"
        verbose_name_plural = "Группы"


class Teacher(Model):
    DIRECTION_CHOISES = (
        ("be", "Back-End"),
        ("fe", "Front-End"),
        ("amm", "SMM")
    )

    avatar = models.ImageField(verbose_name='аватарка', null=True, blank=True)
    first_name = models.CharField(verbose_name="Имя", max_length=250)
    direction = models.CharField(max_length=100, verbose_name="направление",
                                 choices=DIRECTION_CHOISES)
    
    def __str__(self):
        return f"{self.first_name} - {self.first_name}"
    
    class Meta:
        verbose_name = "Ментор"
        verbose_name_plural = "Менторы"


    

# tckb ns 'nj gthtdtk c nt, z ifedehvf
# если ты это перевел с теб я шаувурма


