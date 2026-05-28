from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone

from .models import (
    Standard,
    Subject,
    Chapter,
    StudyMaterial,
    MockTest,
    TestSeries,
    Question,
    Result
)

from payments.models import Purchase


############################################################
# HOME PAGE
############################################################
def home(request):

    standards = Standard.objects.all()
    mocktests = MockTest.objects.all()
    testseries = TestSeries.objects.all()

    return render(request, 'home.html', {
        'standards': standards,
        'mocktests': mocktests,
        'testseries': testseries
    })


############################################################
# STANDARD → SUBJECT
############################################################
def subject_list(request, id):

    standard = get_object_or_404(Standard, id=id)

    subjects = Subject.objects.filter(
        standard=standard
    )

    return render(request, "subjects.html", {
        "standard": standard,
        "subjects": subjects
    })


############################################################
# SUBJECT → CHAPTER
############################################################
def chapter_list(request, id):

    subject = get_object_or_404(Subject, id=id)

    # PREMIUM SUBJECT CHECK
    if subject.is_premium:

        if not request.user.is_authenticated:
            return redirect("/accounts/login/")

        purchased = Purchase.objects.filter(
            user=request.user,
            material_id=id,
            material_type="subject"
        ).exists()

        if not purchased:
            return redirect(f"/payment/buy/{id}/subject/")

    chapters = Chapter.objects.filter(subject=subject)

    return render(request, 'chapters.html', {
        'subject': subject,
        'chapters': chapters
    })


############################################################
# CHAPTER → STUDY MATERIAL
############################################################
def chapter_detail(request, id):

    chapter = get_object_or_404(Chapter, id=id)

    materials = StudyMaterial.objects.filter(
        chapter=chapter
    )

    for m in materials:

        m.is_unlocked = False

        # FREE
        if not m.is_premium:
            m.is_unlocked = True

        # PREMIUM
        elif request.user.is_authenticated:

            purchased = Purchase.objects.filter(
                user=request.user,
                material_id=m.id,
                material_type="study_material"
            ).exists()

            if purchased:
                m.is_unlocked = True

    return render(request, 'chapter_detail.html', {
        'chapter': chapter,
        'materials': materials
    })


############################################################
# VIEW PDF FILE
############################################################
@login_required(login_url='/accounts/login/')
def view_material(request, id):

    material = get_object_or_404(
        StudyMaterial,
        id=id
    )

    if material.is_premium:

        purchased = Purchase.objects.filter(
            user=request.user,
            material_id=id,
            material_type="study_material"
        ).exists()

        if not purchased:
            return redirect(
                f'/payment/buy/{id}/study_material/'
            )

    return redirect(material.pdf.url)


############################################################
# MOCK TEST LIST (SUBJECT WISE)
############################################################
@login_required(login_url='/accounts/login/')
def mocktest_list(request, id):

    subject = get_object_or_404(Subject, id=id)

    tests = MockTest.objects.filter(subject=subject)

    attempted_tests = Result.objects.filter(
        user=request.user
    ).values_list('test_id', flat=True)

    return render(
        request,
        "mocktest_list.html",
        {
            "subject": subject,
            "tests": tests,
            "attempted_tests": attempted_tests
        }
    )


############################################################
# INSTRUCTIONS PAGE
############################################################
@login_required(login_url='/accounts/login/')
def instructions(request, id):

    test = get_object_or_404(
        MockTest,
        id=id
    )

    # CHECK PAYMENT IF TEST IS PREMIUM
    if test.is_premium:

        purchased = Purchase.objects.filter(
            user=request.user,
            material_id=id,
            material_type="mock_test"
        ).exists()

        if not purchased:
            return redirect(
                f"/payment/buy/{id}/mock_test/"
            )

    return render(
        request,
        "instructions.html",
        {
            "test": test
        }
    )


############################################################
# START TEST
############################################################
from django.utils import timezone

@login_required(login_url='/accounts/login/')
def start_test(request, id):

    test = get_object_or_404(MockTest, id=id)

    now = timezone.localtime()   # ✅ FIX timezone

    # ❌ BLOCK BEFORE START TIME
    if test.start_time:
        start_time = timezone.localtime(test.start_time)

        if now < start_time:
            return render(request, "test_not_started.html", {
                "test": test,
                "start_time": start_time
            })

    # ❌ BLOCK IF ALREADY ATTEMPTED
    if Result.objects.filter(user=request.user, test=test).exists():
        return render(request, "already_attempted.html", {"test": test})

    # ❌ BLOCK IF EXPIRED
    if test.end_time:
        end_time = timezone.localtime(test.end_time)

        if now > end_time:
            return render(request, "test_expired.html")

    questions = Question.objects.filter(test=test)

    return render(request, "start_test.html", {
        "test": test,
        "questions": questions
    })

############################################################
# SUBMIT TEST
############################################################
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render, redirect
from .models import MockTest, Question, Result

@login_required(login_url='/accounts/login/')
def submit_test(request, id):

    test = get_object_or_404(MockTest, id=id)

    questions = Question.objects.filter(test=test)

    score = 0
    total = questions.count()

    for q in questions:
        selected_answer = request.POST.get(str(q.id))

        if selected_answer:
            if int(selected_answer) == q.correct_option:
                score += 1

    # ✅ CORRECT WAY
    Result.objects.create(
        user=request.user,   # ✔️ correct
        test=test,
        score=score,
        total=total
    )

    return render(request, "result.html", {
        "test": test,
        "score": score,
        "total": total
    })
############################################################
# TEST SERIES PDF VIEW
############################################################
@login_required(login_url='/accounts/login/')
def view_testseries(request, id):

    series = get_object_or_404(
        TestSeries,
        id=id
    )

    if series.is_premium:

        purchased = Purchase.objects.filter(
            user=request.user,
            material_id=id,
            material_type="test_series"
        ).exists()

        if not purchased:

            return redirect(
                f"/payment/buy/{id}/test_series/"
            )

    return redirect(series.file.url)