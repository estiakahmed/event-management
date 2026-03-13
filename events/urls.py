from django.contrib import admin
from django.urls import path
from events.views import HomePage,Create_category,Create_event,Add_Event_participant,Dashboard,event_view,Event_delete,Update_Event
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("", HomePage,name="homepage"),
    path('event-category/',Create_category, name='categoryurl'),
    path('create-event/',Create_event,name='eventurl'),
    path('event-participant/',Add_Event_participant,name='event_partipant'),
    path('dashboard/',Dashboard,name='dashboard'),
    path('event/<int:id>/',event_view,name='event_view'),
    path('event/delete/<int:pk>/',Event_delete,name='delete_event'),
    path('event/update/<int:id>/',Update_Event,name='update_event')
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) 