from django.shortcuts import redirect
from django.contrib import messages


def role_required(allowed_roles=[]):
    def decorator(view_func):
        def wrapper(request, *args, **kwargs):
            if request.user.is_authenticated:
                group = request.user.groups.first()

                if group and group.name in allowed_roles:
                    return view_func(request, *args, **kwargs)
                else:
                    # ✅ prevent duplicate messages
                    storage = messages.get_messages(request)
                    if not any("not authorized" in str(m) for m in storage):
                        messages.error(request, "You are not authorized!")

                    return redirect('homepage')
            else:
                return redirect('login')
        return wrapper
    return decorator