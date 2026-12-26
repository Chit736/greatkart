from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Account

# Register your models here.

class AccountAdmin(UserAdmin):
    list_display =('email', 'first_name', 'last_name', 'username', 'last_login','date_joined','is_active')  # admin က account စရင်းတွေကြည့်တဲ့ အခါ ဘယ် column ကိုပြရမလည်းဆိုတာကို သတ်မှတ်ပေးတာပါ
    list_display_links = ('email', 'first_name', 'last_name')  # ကျွန်တ်ောတို့ ပြထားတဲ့ စရင်း column တွေထဲကမှ link အဖြစ်ပြထားတဲ့အရာတွေ
    readonly_fields = ('last_login', 'date_joined') # admin က ကြည့်လို့ရပေမဲ့ ပြင်လို့မရတဲ့ field
    ordering = ('-date_joined',)   #admin စရင်းကို ဘယ်လိုစီမလည်း သတ်မှတ်တာပါ (-) ဆိုတာကလည်း အသစ်ဆုံးကို အပေါ်မှာ ပြစေတာ

    filter_horizontal=() # ManyToMany field တွေကို ရွေးတဲ့အခါမှာ ဘယ်လိုပြမလဲ သတ်မှတ်တာ. () ဆိုတာက ဘာfilter မှာမလိုဘူးလို့ဆိုလိုတာပါ.
    list_filter = () # စာရင်းရဲ့ ညာဘက်မှာ filter box ထည့်ချင်တဲ့ field
    fieldsets = () # User ကို edit လုပ်တဲ့ page မှာ field တွေကို အုပ်စုဖွဲ့ပြီး ပြသမယ့်ပုံစံ သတ်မှတ်တာပါ. () ဆိုတာက field တွေကို အကုန်မပြဘူး ပျောက်သွားမာဆို့တဲ့ အဓိပါယ်ပါ.
admin.site.register(Account, AccountAdmin)

