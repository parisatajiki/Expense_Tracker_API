from django.shortcuts import render
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from expense_app.models import Expense
from expense_app.serializer import ExpenseSerializer




class AddExpense(APIView):
    def post(self, request):
        serializer = ExpenseSerializer(data=request.data)
        if serializer.is_valid():
            if request.user.is_authenticated:
                serializer.validated_data['user'] = request.user
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            else:
                return Response({'user':'first login'}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ExpenseList(APIView):
    def get(self, request):
        if request.user.is_authenticated:
            expenses = Expense.objects.filter(user=request.user)
            serializer = ExpenseSerializer(instance=expenses, many=True)
            return Response(serializer.data)
        return Response({'user': 'first login'}, status=status.HTTP_400_BAD_REQUEST)


class ExpenseDelete(APIView):
    def delete(self, request, pk):
        if request.user.is_authenticated:
            Expense.objects.get(pk=pk).delete()
            return Response({'response':'deleted successfully'}, status=status.HTTP_200_OK)
        return Response({'user': 'first login'}, status=status.HTTP_400_BAD_REQUEST)


class ExpenseUpdate(APIView):
    def put(self, request, pk):
        if request.user.is_authenticated:
            expense = Expense.objects.get(pk=pk)
            if expense.user != request.user:
                return Response({'message': 'Forbidden'}, status=status.HTTP_403_FORBIDDEN)
            serializer = ExpenseSerializer(data=request.data,instance=expense, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'user': 'first login'}, status=status.HTTP_400_BAD_REQUEST)


class ExpenseFiltterCategory(APIView):
    def get(self, request):
        if not request.user.is_authenticated:
            return Response({'user': 'first login'}, status=status.HTTP_400_BAD_REQUEST)
        expenses = Expense.objects.filter(user=request.user)
        cat = request.data.get('category')
        expenses = expenses.filter(category=cat)
        serializer = ExpenseSerializer(expenses, many=True)
        return Response(serializer.data)
