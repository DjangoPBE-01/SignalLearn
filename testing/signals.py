from django.db.models.signals import post_save, pre_save, post_delete, pre_delete, m2m_changed
from django.dispatch import receiver
from django.contrib.auth import get_user_model

from .models import StudentProfile, Course

User = get_user_model()


@receiver(pre_save, sender=User)
def pre_save_user(sender, instance, **kwargs):
    print(f"Pre-save signal triggered for User: {instance.username}")
    
    
    
    
@receiver(post_save, sender=User)
def create_student_profile(sender, instance, created, **kwargs):
    
    if created:
        StudentProfile.objects.create(user=instance, full_name=instance.username)
        print("StudentProfile created for user:", instance.username)
    
    else:
        print("User instance updated, but not created. No StudentProfile created.")
        


@receiver(m2m_changed, sender=StudentProfile.courses.through)
def track_student_courses(sender, instance, action, pk_set, **kwargs):
    
    # 1. POST_ADD: Kurs qo'shilganda ishlaydi
    if action == "post_add":
        student_profiles = StudentProfile.objects.filter(pk__in=pk_set)
        student_names = ", ".join(sp.full_name for sp in student_profiles)
        added_courses = Course.objects.filter(pk__in=pk_set)
        names = ", ".join(c.name for c in added_courses) 
        print(f"[QO'SHILDI] {student_names} yangi kurslarga yozildi: {names}")

    # 2. POST_REMOVE: Kurs olib tashlanganda ishlaydi
    elif action == "post_remove":
        student_profiles = StudentProfile.objects.filter(pk__in=pk_set)
        student_names = ", ".join(sp.full_name for sp in student_profiles)
        removed_courses = Course.objects.filter(pk__in=pk_set)
        names = ", ".join(c.name for c in removed_courses)
        print(f"[O'CHIRILDI] {student_names} quyidagi kurslarni tark etdi: {names}")

    # 3. POST_CLEAR: Barcha kurslar tozalanganda ishlaydi
    elif action == "post_clear":
        print(f"[TOZALANDI] {instance}ning barcha kurslari bekor qilindi!")