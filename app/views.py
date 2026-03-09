from django.shortcuts import render, redirect
from .models import Employee, Leave
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def home(request):
    employees_count = Employee.objects.count()
    leave_request_count = Leave.objects.count()

    # We need context processor to display the requests on all the pages. 

    context = {
        'employees_count': employees_count,
        'leave_request_count': leave_request_count,
    }
    return render(request, 'index.html', context)


@login_required
def employees(request):
    employees = Employee.objects.all()
    return render(request, 'employees.html', {'employees': employees,})


@login_required
def leaves(request):
    if request.user.is_superuser:
        leaves = Leave.objects.all()
        print(leaves.query)
    else:
        login_employee = Employee.objects.get(user=request.user)
        
        leaves = Leave.objects.filter(employee=login_employee)
    return render(request, 'leaves.html', {"leaves": leaves})

@login_required
def requests(request):
    leaves = Leave.objects.filter(status="Pending")
    return render(request, 'requests.html', {'leaves':leaves,})


@login_required
def update_leave(request, pk):
    leave = Leave.objects.get(id=pk)
    if request.method == "POST":
        new_status = request.POST.get('leave_status')
        leave.status = new_status
        leave.save()
        return redirect("/requests")
    return render(request, 'update_leave.html')


@login_required
def add_employee(request):
    if request.method == "POST":
        fname = request.POST.get('first_name')
        lname = request.POST.get('last_name')
        e_id = request.POST.get('employee_id')
        deptt = request.POST.get('department')
        form_email = request.POST.get('email')
        form_phone = request.POST.get('phone')
        form_dob = request.POST.get('dob')
        form_address = request.POST.get('address')

        # Create an object of Employee
        # Save that object to the table
        Employee.objects.create(employee_ID=e_id, first_name=fname, last_name=lname, phone=form_phone,
                                email=form_email, dob=form_dob, department=deptt, address=form_address)

        # Redirect to the Employees table page
        return redirect("/employees")

    return render(request, 'add_employee.html')


@login_required
def update_employee(request, pk):
    employee = Employee.objects.get(id=pk)
    if request.method == "POST":
        # Fetch the data from the form
        fname = request.POST.get('first_name')
        lname = request.POST.get('last_name')
        e_id = request.POST.get('employee_id')
        deptt = request.POST.get('department')
        form_email = request.POST.get('email')
        form_phone = request.POST.get('phone')
        form_dob = request.POST.get('dob')
        form_address = request.POST.get('address')

        # Replace the object values with the new ones
        employee.employee_ID = e_id
        employee.first_name = fname
        employee.last_name = lname
        employee.phone = form_phone
        employee.email = form_email
        employee.dob = form_dob
        employee.department = deptt
        employee.address = form_address

        # Save the object
        employee.save()

        # Redirect to the homepage
        return redirect("/employees")
    return render(request, 'update_employee.html', {'employee': employee})


@login_required
def delete_employee(request, pk):
    employee = Employee.objects.get(id=pk)
    employee.delete()
    return redirect("/employees")


@login_required
def employee_dashboard(request):
    login_user = request.user
    employee = Employee.objects.get(user=login_user)
    user_leaves = Leave.objects.filter(employee=employee)

    context = {
        'employee': employee,
        'leaves': user_leaves
    }

    return render(request, 'employee_dashboard.html', context)


def login_view(request):
    if request.method == "POST":
        # Fetch the values from the form
        uname = request.POST['username']
        password = request.POST['password']

        # Authenticate the user
        user = authenticate(request, username=uname, password=password)
        if user is not None:
            # if yes:

            # login the user
            login(request, user)

            if request.user.is_superuser:
                # redirect to the dashboard page
                return redirect("/")
            else:
                # ṛedirect to Employee dashboard
                return redirect("/employee_dashboard")

            # else:
        else:
            # Message: Invalid credentials. Please try again.
            messages.info(request, "Invalid credentials. Please try again")
            # redirect to the login page
            return redirect("/login")

    return render(request, 'login.html')


def signup(request):
    if request.method == "POST":
        # Fetch the values from the form
        fname = request.POST['first_name']
        lname = request.POST['last_name']
        uname = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        conf_password = request.POST['conf_password']

        # Validations (Unique username | Both passwords match)

        if password == conf_password:
            if User.objects.filter(username=uname).exists():

                # Message: User name already exists
                messages.info(
                    request, "Username already exists. Please try again")

                # Redirect to the signup page
                return redirect("/signup")
            else:
                # New User create
                user = User.objects.create_user(
                    username=uname, first_name=fname, last_name=lname, email=email, password=password)

                # New Employee Create
                Employee.objects.create(user=user,
                    first_name=fname, last_name=lname, email=email)

                # Redirect to the login page
                messages.info(request, "Signup successful. Please login now")
                return redirect("/login")
        else:
            # Message: Passwords do not match
            messages.info(request, "Passwords do not match. Please try again")

            # Redirect to the signup page
            return redirect("/signup")

    return render(request, 'signup.html')


def logout_view(request):
    logout(request)
    messages.info(
        request, "Logged out Successfully. Please log in to continue.")
    return redirect("/login")

@login_required
def apply_leave(request):
    login_user = request.user
    employee = Employee.objects.get(user=login_user)

    if request.method == "POST":
        # Fetch the details from the form 
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date')
        num_of_leaves = request.POST.get('leaves_num')
        type_of_leaves = request.POST.get('leave_type')
        note = request.POST.get('note')

        # Create a leave object after collecting all the values
        new_leave = Leave.objects.create(employee=employee, start_date=start_date, end_date=end_date, num_leaves=num_of_leaves, leave_type=type_of_leaves, status="Pending", note=note)

        # Save the object
        # Redirect to the leaves 
        return redirect("/employee_dashboard")
    return render(request, 'apply_leave.html')


# WET: Write Everything Twice
# DRY: Don't Repeat Yourself