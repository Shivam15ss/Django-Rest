from django.shortcuts import render ,get_object_or_404
# from django.http import JsonResponse
import employees
from students.models import Student
from .serializers import StudentSerializer , EmployeeSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from employees.models import Employee
from django.http import Http404
from rest_framework import mixins , generics ,viewsets
from blogs.models import Blog , Comment
from blogs.serializers import BlogSerializer , CommentSerializer
from .paginations import CustomPagination
from employees.filters import EmployeeFilter
from rest_framework.filters import SearchFilter , OrderingFilter
from rest_framework import filters

# Create your views here.
@api_view(['GET','POST'])
def students(request):
    if request.method == 'GET':
        # Get all the data from the Student Table
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data , status=status.HTTP_200_OK)
    elif request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data , status=status.HTTP_201_CREATED)
        print(serializer.errors)
        return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)
    
        # students = Student.objects.all()
    # students_list = list(students.values())
    # return JsonResponse(students_list, safe=False)

    
@api_view(['GET','POST','PUT','DELETE'])
def studentsDetail(request , pk):
    try:
        student = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method =='GET':
        serializer = StudentSerializer(student)
        return Response(serializer.data , status=status.HTTP_200_OK)
    
    elif request.method == 'PUT':
        serializer = StudentSerializer(student , data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer)
        else:
            return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)
        
    elif request.method == 'DELETE':
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# class Employees(APIView):                      #class based API use APIView
#     def get(self, request):
#         employees = Employee.objects.all()
#         serializer = EmployeeSerializer(employees,many=True)
#         return Response(serializer.data , status=status.HTTP_200_OK)
    
#     def post(self,request):
#         serializer = EmployeeSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         print(serializer.errors)
#         return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)
        
# class EmployeesDetail(APIView):
#     def get_object(self , pk):
#         try:
#             return Employee.objects.get(pk=pk)
#         except Employee.DoesNotExist:
#             raise Http404
    
#     def get(self,request,pk):
#         employee = self.get_object(pk)
#         serializer = EmployeeSerializer(employee)
#         return Response(serializer.data , status=status.HTTP_200_OK)
    
#     def put(self,request,pk):
#         remployee = self.get_object(pk)
#         serializer = EmployeeSerializer(employee , data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_200_OK)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def delete(self,request,pk):
#         employees = self.get_object(pk)
#         employees.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)


"""
#mixins
class Employees(mixins.ListModelMixin, mixins.CreateModelMixin , generics.GenericAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request) 
    
class EmployeesDetail(mixins.RetrieveModelMixin, mixins.UpdateModelMixin , mixins.DestroyModelMixin , generics.GenericAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    def get(self, request , pk):
        return self.retrieve(request , pk)

    def put(self, request , pk):
        return self.update(request , pk) 
    
    def delete(self, request , pk):
        return self.destroy(request , pk) 
"""

"""
# Generics

class Employees(generics.ListCreateAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

class EmployeesDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    lookup_field ='pk'
"""

"""
#viewSet
class EmployeeViewset(viewsets.ViewSet):
    def list(self, request):
        queryset = Employee.objects.all()
        serialzer = EmployeeSerializer(queryset, many=True)
        return Response(serialzer.data)
    
    def create(self, request):
        serializer = EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors)
    
    def retrieve(self, request , pk=None):
        employee = get_object_or_404(Employee ,pk=pk)
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data , status=status.HTTP_200_OK)
    
    def update(self,request, pk=None):
        employee =get_object_or_404(Employee , pk=pk)
        serializer = EmployeeSerializer(employee, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    
    def delete(self, request ,pk=None):
        employee = get_object_or_404(Employee ,pk=pk)
        employee.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

"""

#ModelViewSet

class EmployeeViewset(viewsets.ModelViewSet):
        queryset = Employee.objects.all()
        serializer_class = EmployeeSerializer
        pagination_class = CustomPagination
        # filterset_fields = ['designation', 'emp_id' ,'name'] 
        filterset_class = EmployeeFilter
 




class Blogs(generics.ListCreateAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    filter_backends = [SearchFilter , OrderingFilter]
    search_fields = ['blog_title','blog_body']
    Ordering_fields = ['id']

class Comments(generics.ListCreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer




class BlogsDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    lookup_field ='pk'

class CommentsDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    lookup_field ='pk'
