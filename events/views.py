from django.shortcuts import render,redirect,get_object_or_404
from events.forms import CategoryForm,EventForm,AddParticipantForm
from django.contrib import messages
from events.models import Event,Participant
from django.utils import timezone
from django.db.models import Count, Q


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

# def Dashboard(request):
#     return render(request,"dashbaord.html")

# form views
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




def Add_Event_participant(request):
    if request.method == "POST":
        form = AddParticipantForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"Participant Added Successfully")
            return redirect('event_partipant')
    else:
        form = AddParticipantForm()
    
    context={
        'form':form
    }
    return render(request,"participant.html",context)



def Dashboard(request):

    today = timezone.now().date()

    filter_type = request.GET.get('type')

    events = None
    participants = None

    if filter_type == "upcoming":
        events = Event.objects.filter(date__gte=today)

    elif filter_type == "past":
        events = Event.objects.filter(date__lt=today)

    elif filter_type == "participants":
        participants = Participant.objects.all()

    else:
        events = Event.objects.all()

    total_participants = Participant.objects.count()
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