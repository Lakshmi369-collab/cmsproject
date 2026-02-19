from django.shortcuts import render, redirect, get_object_or_404
from .models import Course, Student, Teacher
from django.contrib.auth.models import User,auth
from django.contrib import messages
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required

# Create your views here.
# Home page
def home(request):
    return render(request, 'home.html')

# Add course page
@login_required(login_url='home')
def add_course(request):
    return render(request, 'add_course.html')

# Save course to DB
@login_required(login_url='home')
def add_coursedb(request):
    if request.method == "POST":
        course_name = request.POST.get('course')
        course_fee = request.POST.get('fee')

        course = Course(course_name=course_name, fee=course_fee)
        course.save()
        
        messages.success(request, "Course added successfully!")
        return redirect('add_course')

# Add student page
@login_required(login_url='home')
def add_student(request):
    courses = Course.objects.all()
    return render(request, 'add_student.html', {'course': courses})    

# Save student to DB
@login_required(login_url='home')
def add_studentdb(request):
    if request.method == 'POST':
        student_name = request.POST['full_name']
        student_address = request.POST['address']
        age = request.POST['age']
        jdate = request.POST['jdate']
        sel = request.POST['sel']

        course1 = Course.objects.get(id=sel)

        student = Student(
            student_name=student_name,
            student_address=student_address,
            student_age=age,
            joining_date=jdate,
            course=course1
        )
        student.save()
        
        messages.success(request, "Student added successfully!")
        return redirect('add_student')


@login_required(login_url='home')
def showstd_details(request):
    student=Student.objects.all()
    return render(request,'showstd_details.html',{'students':student})


@login_required(login_url='home')
def showth_details(request):
    teachers = Teacher.objects.select_related('user', 'Course')
    return render(request, 'showth_details.html', {'teachers': teachers})


@login_required(login_url='home')
def delete_teacher(request, id):
    teacher = get_object_or_404(Teacher, id=id)
    teacher.user.delete() 
    return redirect('showth_details')

@login_required(login_url='home')
def edit_db(request, id):
    student = get_object_or_404(Student, id=id)
    courses = Course.objects.all()

    if request.method == 'POST':
        student.student_name = request.POST.get('name')
        student.student_address = request.POST.get('address')
        student.student_age = request.POST.get('age')
        student.joining_date = request.POST.get('jdate')

        course_id = request.POST.get('course')
        student.course = Course.objects.get(id=course_id)


        student.save()
        return redirect('showstd_details')

    return render(request, 'edit.html', {
        'student': student,
        'courses': courses
    })


@login_required(login_url='home')
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('showstd_details')





def signup(request):
    courses = Course.objects.all()
    return render(request, 'signup.html', {'course': courses})


def th_signup(request):
    if request.method == 'POST':
        fname = request.POST.get('fname', '').strip()
        lname = request.POST.get('lname', '').strip()
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        cpassword = request.POST.get('cpassword', '')
        address = request.POST.get('address', '').strip()
        age = request.POST.get('age', '')
        email = request.POST.get('email', '').strip()
        contact = request.POST.get('contact', '').strip()
        sel = request.POST.get('sel')
        img = request.FILES.get('img')

        # 🔴 EMPTY FIELD CHECK
        if not all([fname, lname, username, password, cpassword, address, age, email, contact, sel]):
            messages.error(request, "Please fill all fields")
            return redirect('signup')

        # 🔴 Password check
        if password != cpassword:
            messages.error(request, "Passwords do not match")
            return redirect('signup')

        # 🔴 Username exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('signup')

        # 🔴 Email exists
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('signup')
        
        if not email.endswith('.com'):
            messages.success(request, 'Invalid email')
            return redirect('signup')

        # 🔴 Contact validation (10 digits)
        if not contact.isdigit() or len(contact) != 10:
            messages.error(request, "Contact number must be 10 digits")
            return redirect('signup')

        # ✅ Create User
        user = User.objects.create_user(
            first_name=fname,
            last_name=lname,
            username=username,
            password=password,
            email=email
        )

        course1 = Course.objects.get(id=sel)

        Teacher.objects.create(
            user=user,
            address=address,
            age=age,
            contact=contact,
            img=img,
            Course=course1
        )

        messages.success(request, "Teacher signup successful!")
        return redirect('signup')

    return redirect('signup')


def login1(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not username or not password:
            messages.error(request, "Username and password required")
            return redirect('home')

        user = auth.authenticate(username=username, password=password)

        if user is not None:
            login(request, user)
            if user.is_staff:
                return redirect('adminpanel')
            else:
                return redirect('th_home')
        else:
            messages.error(request, "Invalid username or password")
            return redirect('home')

    return render(request, 'home.html')


def usercreate(request):
    if request.method == 'POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        username = request.POST['username']
        password = request.POST['password']
        cpassword = request.POST['confirm_password']
        email = request.POST['email']
        contact = request.POST['contact']   # coming from form

        # 1️⃣ Password check
        if password != cpassword:
            messages.error(request, 'Password does not match!')
            return redirect('signup')

        # 2️⃣ Username exists check
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists!')
            return redirect('signup')

        # 3️⃣ Email exists check
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists!')
            return redirect('signup')

        # 4️⃣ Contact exists check (stored in username or profile)
        if User.objects.filter(last_name=contact).exists():
            messages.error(request, 'Contact number already exists!')
            return redirect('signup')

        # 5️⃣ Create user
        user = User.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            username=username,
            password=password,
            email=email
        )
        user.save()

        
        return redirect('signup')

    return render(request, 'signup.html')


@login_required(login_url='home')   
def adminpanel(request):
    return render(request,'adminpanel.html')

@login_required(login_url='home')
def th_home(request):
    teacher = Teacher.objects.get(user=request.user)
    return render(request, 'th_home.html', {'teacher': teacher})


@login_required(login_url='home')
def th_profile(request):
    current_user = request.user
    user1 = Teacher.objects.get(user=current_user)
    return render(request, 'th_profile.html', {'teacher': user1})



@login_required(login_url='home')
def th_edit(request):
    teacher = get_object_or_404(Teacher, user=request.user)
    user = teacher.user
    courses = Course.objects.all()

    if request.method == "POST":
        # 🔹 Get form data
        first_name = request.POST.get('first_name', '').strip()
        last_name  = request.POST.get('last_name', '').strip()
        username   = request.POST.get('username', '').strip()
        email      = request.POST.get('email', '').strip()
        address    = request.POST.get('address', '').strip()
        age        = request.POST.get('age', '').strip()
        contact    = request.POST.get('contact', '').strip()
        course_id  = request.POST.get('course')

        # 🔴 EMPTY FIELD CHECK
        if not all([first_name, last_name, username, email, address, age, contact, course_id]):
            messages.error(request, "Please fill all fields")
            return redirect('th_edit')

        # 🔴 Username exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('th_edit')

        # 🔴 Email exists (exclude current user)
        if User.objects.filter(email=email).exclude(id=user.id).exists():
            messages.error(request, "Email already exists")
            return redirect('th_edit')

        # 🔴 Email format
        if not email.endswith('.com'):
            messages.error(request, "Invalid email address")
            return redirect('th_edit')

        # 🔴 Contact validation
        if not contact.isdigit() or len(contact) != 10:
            messages.error(request, "Contact number must be 10 digits")
            return redirect('th_edit')

        # ✅ Save User
        user.first_name = first_name
        user.last_name  = last_name
        user.username   = username
        user.email      = email
        user.save()

        # ✅ Save Teacher
        teacher.address = address
        teacher.age = age
        teacher.contact = contact
        teacher.Course = get_object_or_404(Course, id=course_id)

        if request.FILES.get('img'):
            teacher.img = request.FILES['img']

        teacher.save()

        
        return redirect('th_profile')

    return render(request, 'th_edit.html', {
        'teacher': teacher,
        'courses': courses
    })


@login_required(login_url='home')
def logout(request):
        auth.logout(request)
        return redirect('home')
    