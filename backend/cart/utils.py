from cart.models import Cart

def get_cart_session(request):
    if not request.session.session_key:
        request.session.create()

    session_key = request.session.session_key
    if request.user.is_authenticated:
        carts, created = Cart.objects.get_or_create(profile=request.user)
        return carts, created 
    carts, created = Cart.objects.get_or_create(session_id=session_key)
    return carts, created 