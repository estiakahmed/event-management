from django.contrib import admin
from django.urls import path
from events.views import HomePage,Create_category,Create_event,Admin_Dashboard,event_view,Event_delete,Update_Event,Organizer_dashboard,Participant_dashboard,User_management,Create_Group,change_user_role,activate_user,deactivate_user,delete_group,edit_group,rsvp_event
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("", HomePage,name="homepage"),
    path('event-category/',Create_category, name='categoryurl'),
    path('create-event/',Create_event,name='eventurl'),
    path('dashboard/',Admin_Dashboard,name='dashboard'),
    path('event/<int:id>/',event_view,name='event_view'),
    path('event/delete/<int:pk>/',Event_delete,name='delete_event'),
    path('event/update/<int:id>/',Update_Event,name='update_event'),
    path('event/organizer-dashboard/',Organizer_dashboard,name="organizer_dashboard"),
    path('event/participant-dashboard/',Participant_dashboard,name="participant_dashboard"),
    path('users/role-management/',User_management,name="user_management"),
    path('create-group/',Create_Group,name="create_group"),
    path('change-role/<int:user_id>/', change_user_role, name='change_user_role'),
    path('activate-user/<int:user_id>/', activate_user, name='activate_user'),
    path('deactivate-user/<int:user_id>/', deactivate_user, name='deactivate_user'),
    path('edit-group/<int:id>/', edit_group, name='edit_group'),
    path('delete-group/<int:id>/', delete_group, name='delete_group'),
    path('rsvp/<int:event_id>/', rsvp_event, name='rsvp_event'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) 