from .models import Cart, CartItem
from carts.views import _cart_id


def counter(request):
    cart_count = 0
    if 'admin' in request.path:
        return {}
    else:
        try:
            cart = Cart.objects.filter(cart_id=_cart_id(request))
            cart_items = CartItem.objects.all().filter(cart=cart[:1])
            for cart_item in cart_items:
                cart_count += cart_item.quantity
        except Cart.DoesNotExist:
            cart_count = 0 
    return dict(cart_count=cart_count)









#     1. cart_count = 0 စတင်
# 2. URL မှာ 'admin' ပါလား စစ်
#    → ပါရင် {} ပြန် (ဘာမှ မလုပ်)
# 3. မပါရင်:
#    a. session key နဲ့ Cart ရှာ
#    b. ဒီ Cart ရဲ့ CartItem တွေ ယူ
#    c. Loop ပတ်ပြီး quantity ပေါင်း
# 4. {'cart_count': ...} ပြန်