
from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from .form import AccountDetailsForm


User = get_user_model()


# ==========================================
# 1. CUSTOMER REGISTRATION
# ==========================================

def customer_register(request):

    if request.method == 'POST':

        full_name = request.POST.get('full_name', '').strip()
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if not all([full_name, username, email, password, confirm_password]):
            messages.error(request, 'All fields are required.')
            return redirect('customer_register')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return redirect('customer_register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('customer_register')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered.')
            return redirect('customer_register')

        User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=full_name,
            role=User.Role.CUSTOMER
        )

        messages.success(
            request,
            'Customer account created successfully!'
        )

        return redirect('customer_register')

    return render(request, 'accounts/customer_register.html')


# ==========================================
# 2. RESTAURANT ADMIN REGISTRATION
# ==========================================

def restaurant_admin_register(request):

    if request.method == 'POST':

        full_name = request.POST.get('full_name', '').strip()
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if not all([full_name, username, email, password, confirm_password]):
            messages.error(request, 'All fields are required.')
            return redirect('restaurant_admin_register')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return redirect('restaurant_admin_register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('restaurant_admin_register')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered.')
            return redirect('restaurant_admin_register')

        User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=full_name,
            role=User.Role.RESTAURANT_ADMIN
        )

        messages.success(
            request,
            'Restaurant Admin account created successfully!'
        )

        return redirect('restaurant_admin_register')

    return render(
        request,
        'accounts/restaurant_admin_register.html'
    )


# ==========================================
# 3. USER LOGIN
# ==========================================

def user_login(request):

    if request.user.is_authenticated:
        if request.user.role == User.Role.SUPER_ADMIN:
            return redirect('/admin/')

        elif request.user.role == User.Role.RESTAURANT_ADMIN:
            return redirect('restaurant_dashboard')

        elif request.user.role == User.Role.CUSTOMER:
            return redirect('customer_dashboard')

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        if not username or not password:
            messages.error(
                request,
                'Username and password are required.'
            )
            return redirect('user_login')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            if not user.is_active:
                messages.error(request, 'Your account is inactive.')
                return redirect('user_login')

            login(request, user)

            if user.role == User.Role.SUPER_ADMIN:
                return redirect('/admin/')

            elif user.role == User.Role.RESTAURANT_ADMIN:
                return redirect('restaurant_dashboard')

            elif user.role == User.Role.CUSTOMER:
                return redirect('customer_dashboard')

            logout(request)
            messages.error(request, 'Invalid user role.')
            return redirect('user_login')

        else:
            messages.error(
                request,
                'Invalid username or password.'
            )
            return redirect('user_login')

    return render(request, 'accounts/login.html')


# ==========================================
# 4. USER LOGOUT
# ==========================================

@login_required
def user_logout(request):

    if request.method != 'POST':
        return redirect('user_login')

    logout(request)

    messages.success(
        request,
        'You have logged out successfully.'
    )

    return redirect('user_login')



# ==========================================
# 5. CHANGE PASSWORD
# ==========================================

@login_required
def change_password(request):

    if request.method == 'POST':

        form = PasswordChangeForm(
            user=request.user,
            data=request.POST
        )

        if form.is_valid():

            user = form.save()

            update_session_auth_hash(request, user)

            messages.success(
                request,
                'Your password has been changed successfully!'
            )

            if user.role == User.Role.RESTAURANT_ADMIN:
                return redirect('restaurant_settings')

            elif user.role == User.Role.CUSTOMER:
                return redirect('customer_dashboard')

            return redirect('user_login')

        else:
            messages.error(
                request,
                'Please correct the errors below.'
            )

    else:
        form = PasswordChangeForm(user=request.user)

    return render(
        request,
        'accounts/change_password.html',
        {'form': form}
    )


# ==========================================
# 6. UPDATE ACCOUNT DETAILS
# ==========================================

@login_required
def update_account_details(request):

    if request.user.role != User.Role.RESTAURANT_ADMIN:
        messages.error(
            request,
            'You are not authorized to access this page.'
        )
        return redirect('user_login')

    if request.method == 'POST':
        form = AccountDetailsForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Account details updated successfully!'
            )

            return redirect('update_account_details')

    else:
        form = AccountDetailsForm(instance=request.user)

    return render(
        request,
        'accounts/update_account_details.html',
        {'form': form}
    )