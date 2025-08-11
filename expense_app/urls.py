from django.urls import path
from . views import AddExpense,ExpenseList,ExpenseDelete,ExpenseUpdate,ExpenseFiltterCategory



urlpatterns = [
    path ('add',AddExpense.as_view(),name='add_expense'),
    path ('list',ExpenseList.as_view(),name='expanse_list'),
    path ('delete/<int:pk>',ExpenseDelete.as_view(),name='expense_delete'),
    path ('update/<int:pk>',ExpenseUpdate.as_view(),name='expense_update'),
    path ('filter',ExpenseFiltterCategory.as_view(),name='expense_filter'),
]