from django.contrib import admin

# Register your models here.


from .models import StudentProfile, Course


class CourseInline(admin.TabularInline):
    model = Course.user.through
    extra = 1
    can_delete = False
    template = 'admin/testing/course_inline.html'


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'full_name', 'age', 'created_at', 'updated_at')
    search_fields = ('user__username', 'full_name')
    list_filter = ('created_at', 'updated_at')
    inlines = (CourseInline,)
    

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)