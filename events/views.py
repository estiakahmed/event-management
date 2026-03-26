from django.shortcuts import render,redirect,get_object_or_404
from events.forms import CategoryForm,EventForm,SignupForm,GroupForm
from django.contrib import messages
from events.models import Event
from django.utils import timezone
from django.db.models import Count, Q
from django.contrib.auth.models import User, Group
from django.contrib.auth import authenticate, login, logout
from events.decorators import role_required
from django.contrib.auth.models import Permission
from django.contrib.contenttypes.models import ContentType
from django.contrib.messages import get_messages
from django.core.mail import send_mail
from django.conf import settings









def HomePage(request):
    events = Event.objects.all()
    search = request.GET.get('search')
    start_date =request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    if search:
        events = events.filter(name__icontains=search)
    
    if start_date:
        events = events.filter(date__gtr=start_date)
        
    if end_date:
        events = events.filter(date__lt=end_date)
    
    
    context = {
        'events': events
    }
    return render(request,"index.html",context)


def Create_category(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"Successfully Created Category")
            return redirect('categoryurl')
    else:
        form = CategoryForm()

    context = {
        'form': form
    }

    return render(request, 'category_form.html', context)



def Create_event(request):
    if request.method == "POST":
        eventform = EventForm(request.POST,request.FILES)
        if eventform.is_valid():
            eventform.save()
            messages.success(request,"Event Created Successfully")
            return redirect('eventurl')
    else:
        eventform = EventForm()
    
    context = {
        'eventform' : eventform
    }
    return render(request, "event_form.html",context)



def Update_Event(request, id):
    event = get_object_or_404(Event, id=id)

    if request.method == "POST":
        eventform = EventForm(request.POST, request.FILES, instance=event)
        if eventform.is_valid():
            eventform.save()
            return redirect("dashboard")

    else:
        eventform = EventForm(instance=event)

    context = {
        "eventform": eventform
    }

    return render(request, "event_form.html", context)





@role_required(['Admin'])
def Admin_Dashboard(request):
    today = timezone.now().date()
    filter_type = request.GET.get('type')
    events = None
    participants = None

    if filter_type == "upcoming":
        events = Event.objects.filter(date__gte=today)

    elif filter_type == "past":
        events = Event.objects.filter(date__lt=today)

    else:
        events = Event.objects.all()

    total_participants = User.objects.filter(rsvp_events__isnull=False).distinct().count()
    total_events = Event.objects.count()
    upcoming_events = Event.objects.filter(date__gte=today).count()
    past_events = Event.objects.filter(date__lt=today).count()

    context = {
        "participants": participants,
        "events": events,
        "total_participants": total_participants,
        "total_events": total_events,
        "upcoming_events": upcoming_events,
        "past_events": past_events,
    }

    return render(request, "dashboard.html", context)



def event_view(request,id):
    event = Event.objects.get(id=id)
    context ={
        'event':event
    }
    return render(request,"event_details.html",context)


def Event_delete(request, pk):
    event = get_object_or_404(Event, pk=pk)
    event.delete()
    return redirect('dashboard')


def Login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            if user.is_active:
                login(request, user)
                messages.success(request, "Login successful!")

                group = user.groups.first()

                if group:
                    if group.name == "Admin":
                        return redirect('dashboard')
                    elif group.name == "Organizer":
                        return redirect("organizer_dashboard")
                    else:
                        return redirect("participant_dashboard")
                else:
                    messages.warning(request, "No role assigned")
                    return redirect('homepage')

            else:
                messages.error(request, "Account Not Active")
        else:
            messages.error(request, "Invalid Username or Password")

    return render(request, 'auth/login.html')


def SignUp(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)  
            user.set_password(form.cleaned_data['password'])
            user.save()
            group = Group.objects.get(name='Participant')
            user.groups.add(group)
            messages.success(request, "User Created Successfully")
            return redirect('login')
    else:
        form = SignupForm()    

    context = {
        'form': form
    }  
    return render(request, 'auth/signup.html', context)



def Logout(request):
    # 🔥 clear all old messages
    storage = get_messages(request)
    for _ in storage:
        pass

    logout(request)
    messages.success(request, 'Logout Successful')

    return redirect('login')



def Organizer_dashboard(request):
    return render(request,"organizer_dashboard.html")

@role_required(['Participant'])
def Participant_dashboard(request):
    events = request.user.rsvp_events.all()
    return render(request,"participant_dashboard.html",{'events':events})


@role_required(['Admin'])
def User_management(request):
    users = User.objects.all()
    groups = Group.objects.all()
    context = {
         'users' : users,
         'groups':groups
    }
    return render(request,'user_management.html',context)



@role_required(['Admin'])
def Create_Group(request):
    form = GroupForm(request.POST or None)

    # 🔥 Group permissions by model
    permissions = Permission.objects.filter(content_type__app_label='events')

    grouped_permissions = {}
    groups = Group.objects.all()
    for perm in permissions:
        model = perm.content_type.model  # event / category
        grouped_permissions.setdefault(model, []).append(perm)

    if request.method == 'POST' and form.is_valid():
        group = form.save()
        return redirect('user_management')

    return render(request, 'create_group.html', {
        'form': form,
        'grouped_permissions': grouped_permissions,
        'groups':groups
    })
    
    
    
@role_required(['Admin'])
def change_user_role(request, user_id):
    if request.method == 'POST':
        group_id = request.POST.get('group')

        user = User.objects.get(id=user_id)
        group = Group.objects.get(id=group_id)

        # remove old role
        user.groups.clear()

        # assign new role
        user.groups.add(group)

        messages.success(request, f"{user.username} role updated")

    return redirect('user_management')


@role_required(['Admin'])
def delete_group(request, id):
    group = get_object_or_404(Group, id=id)

    # ❗ prevent deleting core roles
    if group.name in ['Admin', 'Organizer', 'Participant']:
        messages.error(request, "Cannot delete default roles")
        return redirect('create_group')

    group.delete()
    messages.success(request, "Role deleted successfully")

    return redirect('create_group')

@role_required(['Admin'])
def edit_group(request, id):
    group = get_object_or_404(Group, id=id)

    form = GroupForm(request.POST or None, instance=group)

    # group permissions again
    permissions = Permission.objects.filter(content_type__app_label='events')

    grouped_permissions = {}
    for perm in permissions:
        model = perm.content_type.model
        grouped_permissions.setdefault(model, []).append(perm)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "Role updated successfully")
        return redirect('create_group')

    return render(request, 'create_group.html', {
        'form': form,
        'grouped_permissions': grouped_permissions,
        'groups': Group.objects.all()
    })



@role_required(['Admin'])
def activate_user(request, user_id):
    user = User.objects.get(id=user_id)
    user.is_active = True
    user.save()

    messages.success(request, "User activated")
    return redirect('user_management')


@role_required(['Admin'])
def deactivate_user(request, user_id):
    user = User.objects.get(id=user_id)
    user.is_active = False
    user.save()

    messages.warning(request, "User deactivated")
    return redirect('user_management')




@role_required(['Participant'])
def rsvp_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    # ❗ Prevent duplicate RSVP
    if event.participants.filter(id=request.user.id).exists():
        messages.warning(request, "You have already RSVP'd this event")
    else:
        event.participants.add(request.user)
        messages.success(request, "RSVP successful!")
        send_mail(
            subject="RSVP Confirmation",
            message=f"You have successfully RSVP'd for {event.name}",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[request.user.email],
            fail_silently=True,
        )

    return redirect('event_view', id=event.id)


