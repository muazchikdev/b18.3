from django.contrib import admin
from django.utils.safestring import mark_safe
from django.utils.translation import gettext_lazy as _


from .models import Student, Group, Studentmark, Teacher

# Register your models here.

class StudentAdmin(admin.ModelAdmin):
    list_display = ("id","first_name", "last_name", "age", "phone_number","get_avatar",)
    search_fields = ("id","first_name", "last_name", "phone_number")
    list_filter = ("group",)
    # exclude = ("age","parent_phone_number")
    list_per_page = 4

    @admin.display(description=_('Аватарка'))
    def get_avatar(self,student):
        if student.avatar:
            return mark_safe(
                f'<img src="{student.avatar.url}" alt="{student.first_name}"width="100px", height="100px" />'
                
            )
        

class TeacherAdmin(admin.ModelAdmin):
    list_display = ("first_name","direction","get_avatar")
    search_fields = ("first_name","direction",)
    list_filter = ("direction",)

    @admin.display(description=_("Аватарка"))
    def get_avatar(self, teacher):
        if teacher.avatar:
            return mark_safe(
                f'<img src="{teacher.avatar.url}" alt={teacher.first_name}" width="100px" />'
            )
        return '_'


class GroupAdmin(admin.ModelAdmin):
    list_display = ("name","start_date","course","mentor")
    search_fields = ("name", "course","mentor__first_name")
    list_filter = ("course","mentor" )




class StudentMarkAdmin(admin.ModelAdmin):
    list_display = ("id", "student", "mark")
    search_fields = ("id", "student")
    list_display_links = ("id", "student")
    list_filter = ("mark", )
    list_per_page = 3
    
  
    def has_change_permission(self, request, obj = ...):
        return False
    

    def has_add_permission(self, request):
        return False
    

    def has_delete_permission(self, request, obj = ...):
        return False
    
    def has_view_permission(self, request, obj = ...):
        return False
    
admin.site.register(Student,StudentAdmin)
admin.site.register(Group,GroupAdmin)
admin.site.register(Studentmark)
admin.site.register(Teacher, TeacherAdmin)

