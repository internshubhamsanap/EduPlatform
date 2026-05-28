from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required

from django.contrib.auth import logout
from django.shortcuts import redirect
from django.views.decorators.cache import never_cache

from courses.models import (
    Standard,
    Subject,
    Chapter,
    StudyMaterial,
    MockTest,
    TestSeries,
    Result
)

User = get_user_model()


# =========================
# ADMIN LOGIN (EMAIL BASED)
# =========================
def admin_login(request):

    if request.method == "POST":

        email = request.POST.get("username")   # input name stays username
        password = request.POST.get("password")

        try:
            user_obj = User.objects.get(email=email)
        except User.DoesNotExist:
            user_obj = None

        if user_obj:
            user = authenticate(
                request,
                username=user_obj.email,   # email used as username
                password=password
            )
        else:
            user = None

        # ✅ Only allow admin users
        if user is not None and (user.is_staff or user.is_superuser):
            login(request, user)
            return redirect('/adminpanel/')

        return render(request, "adminpanel/login.html", {
            "error": "Invalid admin email or password"
        })

    return render(request, "adminpanel/login.html")


# =========================
# ADMIN LOGOUT
# =========================
def admin_logout(request):
    logout(request)
    request.session.flush()
    return redirect('/adminpanel/login/')


# =========================
# DASHBOARD
# =========================
from django.views.decorators.cache import never_cache
from django.utils.cache import add_never_cache_headers
from django.shortcuts import render

@never_cache
@staff_member_required(login_url='/adminpanel/login/')
def admin_dashboard(request):

    response = render(request, 'adminpanel/dashboard.html', {
        'standards': Standard.objects.count(),
        'subjects': Subject.objects.count(),
        'chapters': Chapter.objects.count(),
        'materials': StudyMaterial.objects.count(),
        'tests': MockTest.objects.count(),
        'users': User.objects.count(),
        'results': Result.objects.count(),
    })

    add_never_cache_headers(response)   # 🔥 IMPORTANT LINE

    return response


# =========================
# STANDARD LIST
# =========================
@staff_member_required(login_url='/adminpanel/login/')
def standard_list(request):

    data = Standard.objects.all()
    return render(request, 'adminpanel/standard_list.html', {'data': data})


# =========================
# SUBJECT LIST
# =========================
@staff_member_required(login_url='/adminpanel/login/')
def subject_list(request):

    data = Subject.objects.select_related('standard')
    return render(request, 'adminpanel/subject_list.html', {'data': data})


# =========================
# CHAPTER LIST
# =========================
@staff_member_required(login_url='/adminpanel/login/')
def chapter_list(request):

    data = Chapter.objects.select_related('subject')
    return render(request, 'adminpanel/chapter_list.html', {'data': data})


# =========================
# STUDY MATERIAL LIST
# =========================
@staff_member_required(login_url='/adminpanel/login/')
def material_list(request):

    data = StudyMaterial.objects.select_related('chapter')
    return render(request, 'adminpanel/material_list.html', {'data': data})


# =========================
# MOCK TEST LIST
# =========================
@staff_member_required(login_url='/adminpanel/login/')
def test_list(request):

    data = MockTest.objects.select_related('subject')
    return render(request, 'adminpanel/test_list.html', {'data': data})


# =========================
# USER LIST
# =========================
@staff_member_required(login_url='/adminpanel/login/')
def user_list(request):

    users = User.objects.all()
    return render(request, 'adminpanel/user_list.html', {'users': users})


# =========================
# RESULT LIST
# =========================
@staff_member_required(login_url='/adminpanel/login/')
def result_list(request):

    results = Result.objects.select_related('user', 'test')
    return render(request, 'adminpanel/result_list.html', {'results': results})




from .forms import *
from django.http import HttpResponse
import csv

###################################################
# ADD STANDARD
###################################################
@staff_member_required(login_url='/adminpanel/login/')
def add_standard(request):

    form = StandardForm()

    if request.method == 'POST':
        form = StandardForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('admin_standards')

    return render(request, 'adminpanel/add_form.html', {'form': form, 'title': 'Add Standard'})


###################################################
# ADD SUBJECT
###################################################
@staff_member_required(login_url='/adminpanel/login/')
def add_subject(request):

    form = SubjectForm()

    if request.method == 'POST':
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('admin_subjects')

    return render(request, 'adminpanel/add_form.html', {'form': form, 'title': 'Add Subject'})


###################################################
# ADD CHAPTER
###################################################
@staff_member_required(login_url='/adminpanel/login/')
def add_chapter(request):

    form = ChapterForm()

    if request.method == 'POST':
        form = ChapterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('admin_chapters')

    return render(request, 'adminpanel/add_form.html', {'form': form, 'title': 'Add Chapter'})


###################################################
# ADD MATERIAL
###################################################
@staff_member_required(login_url='/adminpanel/login/')
def add_material(request):

    form = StudyMaterialForm()

    if request.method == 'POST':
        form = StudyMaterialForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('admin_materials')

    return render(request, 'adminpanel/add_form.html', {'form': form, 'title': 'Add Study Material'})


###################################################
# ADD TEST
###################################################
@staff_member_required(login_url='/adminpanel/login/')
def add_test(request):

    form = MockTestForm()

    if request.method == 'POST':
        form = MockTestForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('admin_tests')

    return render(request, 'adminpanel/add_form.html', {'form': form, 'title': 'Add Mock Test'})


###################################################
# EXPORT USERS
###################################################
@staff_member_required(login_url='/adminpanel/login/')
def export_users(request):

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="users.csv"'

    writer = csv.writer(response)
    writer.writerow(['Email', 'City', 'Phone'])

    for u in User.objects.all():
        writer.writerow([u.email, u.city, u.phone])

    return response