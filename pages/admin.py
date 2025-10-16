from django.contrib import admin
from pages.models import Post, Comment, Student, Course, Enrollment
# Register your models here.
class CommentInline(admin.TabularInline):
    model = Comment
    extra = 1


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("author", "post", "created_at")
    search_fields = ("author", "text")
    list_filter = ("created_at",)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "email")
    search_fields = ("name", "email")
    list_filter = ("enrollment_date",)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "instructor", "credits")
    search_fields = ("title", "instructor")
    list_filter = ("credits",)


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("id", "student", "course", "date_enrolled")
    search_fields = ("student__name", "course__title")
    list_filter = ("date_enrolled",)
