from registrations_app.permissions import MANAGE_REGISTRATIONS


def navigation_context(request):
    return {
        "is_manager": request.user.is_authenticated
        and request.user.has_perm(MANAGE_REGISTRATIONS)
    }
