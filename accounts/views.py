from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect

from .forms import RegisterForm

from django.core.mail import send_mail

from django.conf import settings

import random

from .models import User


def register(request):

    form = RegisterForm()

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            otp = random.randint(1000,9999)

            request.session['otp'] = otp

            request.session['user_data'] = form.cleaned_data

            send_mail(

            'OTP Verification',

            f'Your OTP is {otp}',

            settings.EMAIL_HOST_USER,

            [form.cleaned_data['email']],

            fail_silently=False,

            )

            return redirect('verify_otp')

    return render(request,'register.html',{'form':form})

def verify_otp(request):

    next_url = request.GET.get('next')

    if request.method == 'POST':

        user_otp = request.POST.get('otp')

        if int(user_otp) == request.session.get('otp'):

            data = request.session.get('user_data')

            user = User.objects.create_user(

                username=data['email'],
                email=data['email'],
                password=data['password'],
                first_name=data['first_name'],
                age=data['age'],
                city=data['city'],
                phone=data['phone']
            )

            # after register → go login page with next url
            if next_url:
                return redirect(f'/accounts/login/?next={next_url}')

            return redirect('login')

    return render(request,'verify_otp.html')

from django.contrib.auth import authenticate, login, logout

from django.contrib.auth import authenticate, login

from django.contrib.auth import authenticate, login
from django.contrib.auth import authenticate, login
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

def user_login(request):

    next_url = request.GET.get('next')

    if request.method == 'POST':

        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=email,   # email is used as username
            password=password
        )

        if user is not None:

            login(request, user)

            # 🔥 ADMIN CHECK (VERY IMPORTANT)
            if user.is_staff or user.is_superuser:
                return redirect('/adminpanel/')

            # 🔁 if redirected from another page
            if next_url:
                return redirect(next_url)

            # 👨‍🎓 student dashboard
            return redirect('/dashboard/')

        else:
            return render(
                request,
                'login.html',
                {
                    'error': 'Invalid email or password'
                }
            )

    return render(request, 'login.html')
from django.contrib.auth import logout

from django.contrib.auth import logout
from django.shortcuts import redirect

from django.contrib.auth import logout
from django.shortcuts import redirect

def user_logout(request):

    logout(request)

    request.session.flush()

    response = redirect('/')

    response.delete_cookie('sessionid')

    return response


from courses.models import Result
from django.contrib.auth.decorators import login_required

from django.contrib.auth.decorators import login_required
from courses.models import Result

from django.contrib.auth.decorators import login_required
from courses.models import Result

@login_required(login_url='/accounts/login/')
def dashboard(request):

    results = Result.objects.filter(
        user=request.user
    ).select_related('test').order_by('-created_at')

    return render(
        request,
        'dashboard.html',
        {
            'results': results
        }
    )

