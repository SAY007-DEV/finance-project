# Register your models here.
from django.contrib import admin
from .models import (
    Category, PaymentMode, Transaction, Receivable, 
    Payable, CashFlowForecast, Alert
)
# from .models import Categorys
# from .models import Payments
# from .models import Income
# from .models import Expense
from .models import Settings


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'category_type', 'user', 'created_at']
    list_filter = ['category_type', 'created_at']
    search_fields = ['name', 'user__username']

@admin.register(PaymentMode)
class PaymentModeAdmin(admin.ModelAdmin):
    list_display = ['name', 'user']
    search_fields = ['name', 'user__username']

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['user', 'transaction_type', 'amount', 'category', 'date', 'created_at']
    list_filter = ['transaction_type', 'date', 'category']
    search_fields = ['user__username', 'description']
    date_hierarchy = 'date'
    ordering = ['-date', '-created_at']

@admin.register(Receivable)
class ReceivableAdmin(admin.ModelAdmin):
    list_display = ['party_name', 'amount', 'due_date', 'is_received', 'user']
    list_filter = ['is_received']          # optional cleanup
    search_fields = ['party_name', 'description']
    date_hierarchy = 'due_date'            # ✅ ADD THIS

@admin.register(Payable)
class PayableAdmin(admin.ModelAdmin):
    list_display = ['party_name', 'amount', 'due_date', 'is_paid', 'user']
    list_filter = ['is_paid']               # optional cleanup
    search_fields = ['party_name', 'description']
    date_hierarchy = 'due_date'             # ✅ ADD THIS


@admin.register(CashFlowForecast)
class CashFlowForecastAdmin(admin.ModelAdmin):
    list_display = ['user', 'forecast_date', 'predicted_balance', 'confidence_score']
    list_filter = ['forecast_date', 'user']
    date_hierarchy = 'forecast_date'

@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ['user', 'alert_type', 'severity', 'is_read', 'created_at']
    list_filter = ['alert_type', 'severity', 'is_read', 'created_at']
    search_fields = ['message', 'user__username']

# admin.site.register(Categorys)
# admin.site.register(Payments)
# admin.site.register(Income)
# admin.site.register(Expense)
admin.site.register(Settings)

