from datetime import datetime
import re
from django.http import HttpResponse
from django.shortcuts import redirect, render, get_object_or_404
from myapp.models import * 
from django.contrib.auth.models import User,Group
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth import update_session_auth_hash
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
import random
import string
from django.conf import settings
from datetime import datetime, date as dt_date, time as dt_time
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from datetime import datetime


# Create your views here.
def home(request):
    return render(request,'home.html')
def contact(request):
    return render(request,'contact.html')
def about_us(request):
    return render (request,'about_us.html')
def terms_conditions(request):
    return render(request,'terms_and_condition.html')
def support(request):
    return render(request,'support.html')
def users(request):
    return render(request,'Admin.html')
@login_required
def admin_home(request):
    return render(request,'admin_home.html')
@login_required 
def student_home(request):
    return render(request,'student_home.html')


@login_required
def admin_post(request):
    name=request.POST['name']
    password=request.POST['passwords']
    email=request.POST['email']
    user=User.objects.create_user(username=email,password=password)
    gp=Group.objects.get(name='Admin')
    user.groups.add(gp)
    user.save()
    database=Admin()
    database.user=name
    database.email=email
    database.authuser=user
    database.save()
    return HttpResponse('''<script>alert('Admin Added');window.location='/myapp/admin_home/'</script>''')



@login_required
def add_student(request):
    return render(request, 'Add_Student.html')


@login_required
def student_post(request):

    name = request.POST['student_name']
    email = request.POST['email']
    phone = request.POST['phone']
    place = request.POST['place']

    
    temp_password = ''.join(random.choices('0123456789', k=8)) 

    
    user = User.objects.create_user(username=email, password=temp_password)
    group = Group.objects.get(name='Student')
    user.groups.add(group)
    user.save()

    
    send_mail(
        subject="Your Student Account Created",
        message=(
            f"Dear {name},\n\n"
            "Your account has been created successfully.\n\n"
            f"Username: {email}\n"
            f"Password: {temp_password}\n\n"
            "Please log in and change your password.\n\n"
            "Regards,\nAdmin Team"
        ),
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[email],
        fail_silently=False
    )

    
    student = Student(
        student_name=name,
        email=email,
        phone=phone,
        place=place,
        authuser=user
    )
    student.save()

    return HttpResponse(
        "<script>alert('Student Added. Password sent to email.');"
        "window.location='/myapp/admin_home/';</script>"
    )


def ajax_validate_student(request):
    name = request.GET.get('name', '').strip()
    email = request.GET.get('email', '').strip()
    phone = request.GET.get('phone', '').strip()
    place = request.GET.get('place', '').strip()

    data = {
        'name_error': '',
        'email_error': '',
        'phone_error': '',
        'place_error': ''
    }

    
    if not name:
        data['name_error'] = "Name is required"
    elif len(name) < 3:
        data['name_error'] = "Name must be at least 3 characters"
    elif len(name) > 30:
        data['name_error'] = "Name is too long"
    elif not re.match(r'^[A-Za-z ]+$', name):
        data['name_error'] = "Name can contain only letters and spaces"

    
    email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[A-Za-z]{2,}$'
    if not email:
        data['email_error'] = "Email is required"
    elif not re.match(email_regex, email):
        data['email_error'] = "Enter a valid email address"
    elif User.objects.filter(username=email).exists():
        data['email_error'] = "Email already exists"

    
    if not phone:
        data['phone_error'] = "Phone number is required"
    elif not phone.isdigit():
        data['phone_error'] = "Phone must contain only digits"
    elif phone[0] in ['0', '1', '2', '3', '4']:
        data['phone_error'] = "Invalid phone number"
    elif len(phone) != 10:
        data['phone_error'] = "Phone number must be 10 digits"
    elif Student.objects.filter(phone=phone).exists():
        data['phone_error'] = "Phone number already exists"

    
    if not place:
        data['place_error'] = "Place is required"
    elif len(place) < 2:
        data['place_error'] = "Place name too short"
    elif len(place) > 40:
        data['place_error'] = "Place name too long"
    elif not re.match(r'^[A-Za-z .]+$', place):
        data['place_error'] = "Place can contain only letters"

    return JsonResponse(data)




@login_required
def student_admin_view(request):
    d=Student.objects.all()
    return render(request,'student_admin_view.html',{'data':d})
@login_required
def student_delete(request, id):
    student = Student.objects.get(id=id)
    student.authuser.delete()  
    return HttpResponse('''<script>alert('Deleted successfully');window.location='/myapp/student_admin_view/'</script>''')
@login_required
def student_edit(request,id):
    d=Student.objects.get(id=id)
    return render(request,'student_admin_edit.html',{'data':d}) 


def ajax_validate_studen_edit(request):
    name = request.GET.get('name', '').strip()
    email = request.GET.get('email', '').strip()
    place = request.GET.get('place', '').strip()

    data = {
        'name_error': '',
        'email_error': '',
        'place_error': ''
    }

  
    if not name:
        data['name_error'] = "Name is required"
    elif len(name) < 3:
        data['name_error'] = "Minimum 3 characters"
    elif not re.match(r'^[A-Za-z ]+$', name):
        data['name_error'] = "Only letters allowed"


    email_regex = r'^[^@\s]+@[^@\s]+\.[^@\s]+$'
    if not email:
        data['email_error'] = "Email is required"
    elif not re.match(email_regex, email):
        data['email_error'] = "Enter a valid email (example@mail.com)"

  
    if not place:
        data['place_error'] = "Place is required"
    elif len(place) < 2:
        data['place_error'] = "Place too short"
    elif not re.match(r'^[A-Za-z .]+$', place):
        data['place_error'] = "Invalid place name"

    return JsonResponse(data)

@login_required
def studentt_post(request):
    name=request.POST['name']
    email=request.POST['email']
    place=request.POST['place']
    id=request.POST['id']
    database=Student.objects.get(id=id)
    database.student_name=name
    database.email=email
    database.place=place
    database.save()
    return HttpResponse('''<script>alert('Student details updated successfully');window.location='/myapp/student_admin_view/'</script>''')


@login_required
def student_send_appeal(request):
    return render(request, 'student_send_appeal.html')


@login_required
def student_send_appeal_post(request):
   
    try:
        registration_instance = Registration.objects.get(authuser=request.user)
    except Registration.DoesNotExist:
        return HttpResponse('<script>alert("Registration record not found."); window.location="/myapp/";</script>')

   
    try:
        mark_instance = Mark.objects.get(REGISTRATION=registration_instance)
    except Mark.DoesNotExist:
        return HttpResponse('<script>alert("Mark record not found."); window.location="/myapp/";</script>')

    if Appeal.objects.filter(MARK=mark_instance).exists():
        return HttpResponse('<script>alert("You have already submitted an appeal."); window.location="/myapp/student_appeal_view/";</script>')

    
    appeal_text = request.POST.get('appeal', '').strip()
    if not appeal_text:
        return HttpResponse('<script>alert("Appeal cannot be empty."); window.location="/myapp/student_send_appeal/";</script>')

    
    dbase = Appeal()
    dbase.appeal = appeal_text
    dbase.date = datetime.datetime.now().date()
    dbase.reply = "pending"
    dbase.MARK = mark_instance
    dbase.save()

    return HttpResponse('<script>alert("Appeal filed successfully."); window.location="/myapp/student_appeal_view/";</script>')

@login_required
def admin_manage_mark(request):
    d=Registration.objects.all()  
    return render(request,'Admin_manage_mark.html',{'data':d})

@login_required
def admin_mark_post(request):
    for reg in Registration.objects.all():
        mark = request.POST.get(f'mark_{reg.roll_no}')
        position = request.POST.get(f'position_{reg.roll_no}')
        if mark and position:
            Mark.objects.create(
                REGISTRATION=reg,
                authuser=reg.authuser,
                mark=mark,
                position=position
            )
    return redirect('/myapp/admin_manage_mark/')

@login_required
def Admin_winner(request):
    d=Mark.objects.all()
    return render(request,'Admin_winner.html',{'data':d})
@login_required
def admin_view_appeal(request):
    d = Appeal.objects.all()
    return render(request,'admin_view_appeal.html',{'data1':d})
@login_required
def admin_reply_appeal(request,id):
    return render(request,'appeal_admin_reply.html',{'dataa':id})
@login_required
def admin_reply_post(request):
    reply=request.POST['reply']
    id=request.POST['id']
    databse=Appeal.objects.get(id=id)
    databse.reply=reply
    databse.save()
    return redirect('/myapp/admin_view_appeal/')
   
@login_required
def student_view(request):
    return render(request,'student_home.html')
@login_required
def student_event_view(request):
    d=Event.objects.all()
    return render(request,'student_view_event.html',{'data':d})   
@login_required
def student_registration(request, id):
    event = get_object_or_404(Event, id=id)
    return render(request, 'Student_registration.html', {'event': event})
@login_required
def student_registration_post(request, id):
    name = request.POST['student_name']
    email = request.POST['email']
    phone = request.POST['phone']

    event = get_object_or_404(Event, id=id)

    # Snd email
    send_mail(
        subject="Event Registration Successful",
        message=(
            f"Dear {name},\n\n"
            "You have successfully registered for the event.\n\n"
            f"Event: {event.event}\n"
            f"Date: {event.date}\n"
            f"Time: {event.time}\n"
            f"Venue: {event.venue}\n\n"
            "Please make sure to attend the event on the scheduled date and time.\n"
            "If you have any questions, feel free to contact the event coordinator.\n\n"
            "Thank you for registering.\n"
            "Best wishes,\n"
            "Event Management Team"
        ),
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[email],
    )

    
    database = Registration()
    database.authuser = request.user
    database.student_name = name
    database.student_email = email
    database.student_phone = phone
    database.EVENT = event 
    database.save()

    messages.success(request, "Registration successful!")
    return redirect('/myapp/student_registration_view/')

def validate_student(request):
   
    name = request.GET.get('name', '').strip()
    email = request.GET.get('email', '').strip()
    phone = request.GET.get('phone', '').strip()

    data = {
        'name_error': '',
        'email_error': '',
        'phone_error': ''
    }

   
    if not name:
        data['name_error'] = "Name is required"
    elif len(name) < 3:
        data['name_error'] = "Name must be at least 3 characters"
    elif len(name) > 30:
        data['name_error'] = "Name is too long"
    elif not re.match(r'^[A-Za-z ]+$', name):
        data['name_error'] = "Name can contain only letters and spaces (no =, - or numbers)"


    email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[A-Za-z]{2,}$'
    if not email:
        data['email_error'] = "Email is required"
    elif not re.match(email_regex, email):
        data['email_error'] = "Enter a valid email address"
    elif not User.objects.filter(username=email).exists():
        data['email_error'] = "Email not registered. Use the one you logged in with."

  
    if not phone:
        data['phone_error'] = "Phone number is required"
    elif not phone.isdigit():
        data['phone_error'] = "Phone must contain only digits"
    elif phone[0] in ['0', '1', '2', '3', '4']:
        data['phone_error'] = "Invalid phone number"
    elif len(phone) != 10:
        data['phone_error'] = "Phone number must be 10 digits"


    return JsonResponse(data)

@login_required
def student_registration_view(request):
    d=Registration.objects.filter(authuser=request.user)
    return render(request,'student_registration_view.html',{'data':d}) 
@login_required 
def student_registration_delete(request, pk):
    registration = get_object_or_404(Registration, roll_no=pk)
    registration.delete()
    return HttpResponse('''<script>alert(" Deleted ");window.location="/myapp/student_registration_view/"</script>''')

@login_required
def student_registration_edit(request, roll_no):
    d = get_object_or_404(Registration, roll_no=roll_no)
    j = Event.objects.all()
    return render(request,'student_registration_edit.html',{'dat': d, 'data': j})
@login_required

def student_registration_edit_post(request):
    name=request.POST['name']
    email=request.POST['email']
    phone=request.POST['phone']
    event=request.POST['event']
    database=Registration.objects.get(authuser=request.user)
    database.student_name=name
    database.student_email=email
    database.student_phone=phone
    database.EVENT_id=event
    database.save()
    return HttpResponse('''<script>alert("Edit complete");window.location="/myapp/student_registration_view/"</script>''')
def ajax_validate_student_edit_fields(request):
   
    student_id = request.GET.get('id')  
    name = request.GET.get('name', '').strip()
    email = request.GET.get('email', '').strip()
    phone = request.GET.get('phone', '').strip()

    data = {
        'name_error': '',
        'email_error': '',
        'phone_error': ''
    }


    if not name:
        data['name_error'] = "Name is required"
    elif len(name) < 3:
        data['name_error'] = "Name must be at least 3 characters"
    elif len(name) > 30:
        data['name_error'] = "Name is too long"
    elif not re.match(r'^[A-Za-z ]+$', name):
        data['name_error'] = "Name can contain only letters and spaces (no =, - or numbers)"

   
    email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[A-Za-z]{2,}$'
    if not email:
        data['email_error'] = "Email is required"
    elif not re.match(email_regex, email):
        data['email_error'] = "Enter a valid email address"
    elif not User.objects.filter(username=email).exists():
        data['email_error'] = "Email not registered. Use the one you logged in with."

    
    if not phone:
        data['phone_error'] = "Phone number is required"
    elif not phone.isdigit():
        data['phone_error'] = "Phone must contain only digits"
    elif phone[0] in ['0', '1', '2', '3', '4']:
        data['phone_error'] = "Invalid phone number"
    elif len(phone) != 10:
        data['phone_error'] = "Phone number must be 10 digits"

    return JsonResponse(data)

@login_required
def student_view_result(request):
    o = Mark.objects.filter(authuser=request.user)
    return render(request, 'student_view_result.html', {'data1': o})
@login_required
def student_appeal_view(request):
    d=Appeal.objects.filter(MARK__REGISTRATION__authuser=request.user)
    return render(request,'student_appeal_view.html',{'data':d})
@login_required
def student_complaint_view(request):
    d=Complaint.objects.filter(MARK__REGISTRATION__authuser=request.user)
    return render(request,'student_complaint_view.html',{'data':d})
@login_required
def send_compaint(request):
    return render(request,'send_complaint.html')
@login_required
def send_complaint_post(request):
    complaint=request.POST['complaint']
    id=Mark.objects.get(authuser=request.user)
    dbase=Complaint()
    dbase.complaint=complaint
    dbase.date=datetime.now().date()
    dbase.reply="pending"
    dbase.MARK=id
    dbase.save()
    return HttpResponse('''<script>alert("Complaint filed");window.location="/myapp/student_view/"</script>''')
@login_required
def admin_complaint_view(request):
    d=Complaint.objects.all()
    return render(request,'admin_view_complaint.html',{'data1':d})
@login_required
def admin_comp_reply(request,id):
    return render(request,'admin_reply_complaint.html',{'dataa':id})
@login_required
def admin_comp_post(request):
    reply=request.POST['reply']
    id=request.POST['id']
    database=Complaint.objects.get(id=id)
    database.reply=reply
    database.save()
    return redirect('/myapp/admin_complaint_view/')


def loginn(request):
    return render(request,'login.html')

def login_post(request):
    user=request.POST['user']
    password=request.POST['password']
    user=authenticate(request,username=user,password=password)
    if user is not None:
        login(request, user) 
        if user.groups.filter(name='Admin').exists():
            return redirect('/myapp/admin_home/')
        elif user.groups.filter(name='Student').exists():
            return redirect('/myapp/student_home/')
        else:
            return redirect('/myapp/loginn/')
    else:
        return redirect('/myapp/loginn/')
@login_required
def event_management(request):
    return render(request,'event_management.html')
@login_required
def event_post(request):
    name=request.POST['name']
    description=request.POST['description']
    date=request.POST['date']
    time=request.POST['time']
    venue=request.POST['venue']
    database=Event()
    database.event=name
    database.description=description
    database.date=date
    database.time=time
    database.venue=venue
    database.save()
    return HttpResponse('''<script>alert('Added');window.location='/myapp/admin_home/'</script>''')

@require_GET
def ajax_validate_event(request):
    event_name = request.GET.get('name', '').strip()
    description = request.GET.get('description', '').strip()
    date = request.GET.get('date', '').strip()
    time = request.GET.get('time', '').strip()
    venue = request.GET.get('venue', '').strip()

    response = {}

    
    if event_name and Event.objects.filter(event__iexact=event_name).exists():
        response['event_error'] = "An event with this name already exists."

   
    if description and len(description) < 5:
        response['description_error'] = "Description must be at least 5 characters."

   
    if date:
        try:
            event_date = datetime.datetime.strptime(date, "%Y-%m-%d").date()
            if event_date < datetime.date.today():
                response['date_error'] = "Date cannot be in the past."
        except ValueError:
            response['date_error'] = "Invalid date format."

   
    if time:
        try:
            datetime.datetime.strptime(time, "%H:%M")
        except ValueError:
            response['time_error'] = "Invalid time format."

    
    if venue and date:
        if Event.objects.filter(venue__iexact=venue, date=date).exists():
            response['venue_error'] = "Another event is already scheduled at this venue on this date."

    return JsonResponse(response)

@login_required
def event_view(request):
    d=Event.objects.all()
    return render(request,'event_view.html',{'data':d})

@login_required
def event_delete(request,id):
    Event.objects.filter(id=id).delete()
    return HttpResponse('''<script>alert('Event delete successfully');window.location='/myapp/event_view/'</script>''')
@login_required
def event_edit(request,id):
    d=Event.objects.get(id=id)
    return render(request,'event_edit.html',{'data':d}) 
@login_required 
def event_edit_post(request):
    event=request.POST['name']
    description=request.POST['description']
    date=request.POST['date']
    time=request.POST['time']
    venue=request.POST['venue']
    id=request.POST['id']
    database=Event.objects.get(id=id)
    database.event=event
    database.description=description
    database.date=date
    database.time=time
    database.venue=venue
    database.save()
    return HttpResponse('''<script>alert('Event added successfully');window.location='/myapp/event_view/'</script>''')
from django.http import JsonResponse
from django.views.decorators.http import require_GET
import datetime

@require_GET
def ajax_validate_event_edit(request):
    """
    AJAX validation for Edit Event form
    Validates:
        - Event Name, Description, Venue: letters & spaces only
        - Date: cannot be in the past
        - Time: valid HH:MM
    No database checks.
    """
    event_name = request.GET.get('name', '').strip()
    description = request.GET.get('description', '').strip()
    date = request.GET.get('date', '').strip()
    time = request.GET.get('time', '').strip()
    venue = request.GET.get('venue', '').strip()

    response = {}

    # Event Name validation
    if event_name:
        if not event_name.replace(" ", "").isalpha():
            response['name_error'] = "Event name can contain only letters and spaces."
        elif len(event_name) < 2:
            response['name_error'] = "Event name must be at least 2 characters."

    # Description validation
    if description:
        if not description.replace(" ", "").isalpha():
            response['description_error'] = "Description can contain only letters and spaces."
        elif len(description) < 5:
            response['description_error'] = "Description must be at least 5 characters."

    # Venue validation
    if venue:
        if not venue.replace(" ", "").isalpha():
            response['venue_error'] = "Venue can contain only letters and spaces."
        elif len(venue) < 2:
            response['venue_error'] = "Venue must be at least 2 characters."

    # Date validation
    if date:
        try:
            event_date = datetime.datetime.strptime(date, "%Y-%m-%d").date()
            if event_date < datetime.date.today():
                response['date_error'] = "Date cannot be in the past."
        except ValueError:
            response['date_error'] = "Invalid date format."

    # Time validation
    if time:
        try:
            datetime.datetime.strptime(time, "%H:%M")
        except ValueError:
            response['time_error'] = "Invalid time format (HH:MM)."

    return JsonResponse(response)


def password(request):
    return render(request,'student_password_change.html')

def passsword_post(request):
    if request.method == 'POST':
        old = request.POST['old']
        new = request.POST['new']
        conf = request.POST['conf']
        user = request.user

        if user.check_password(old):
            if new == conf:
                user.set_password(new)
                user.save()
                # Keep the user logged in
                update_session_auth_hash(request, user)
                messages.success(request, 'Password changed successfully!')
                return redirect('/myapp/student_view/')
            else:
                messages.error(request, 'New password and confirm password do not match')
                return redirect('/myapp/password/')
        else:
            messages.error(request, 'Old password is incorrect')
            return redirect('/myapp/password/')
    else:
        return redirect('/myapp/password/')


def forget_password(request):
    return render(request, 'forget_password.html')


def forget_password_post(request):
    email = request.POST['email']

    try:

        user = User.objects.get(username=email)
    except User.DoesNotExist:
        return HttpResponse("<script>alert('Email not registered');""window.location='/myapp/forget_password/';</script>")
    temp_password = ''.join(
        random.choices(string.ascii_letters + string.digits, k=8)
    )
    user.set_password(temp_password)
    user.save()

    # snd email
    send_mail(
        'Password Reset',
        f'Your temporary password is: {temp_password}',
        'noreply@myapp.com',
        [email],
        fail_silently=False
    )

    return HttpResponse("<script>alert('Temporary password sent to your email');""window.location='/myapp/loginn/';</script>")
def user_logout(request):
    logout(request)
    return redirect('/myapp/loginn/')