from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from webapp.serializers import *
from django.contrib.auth import authenticate
import ast

from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser

from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
import json
# Generate Token Manually
def get_tokens_for_user(user):
  refresh = RefreshToken.for_user(user)
  return {
      'refresh': str(refresh),
      'access': str(refresh.access_token),
  }


class ProfileCreate(APIView):
       @swagger_auto_schema(
            request_body=ProfileSerializers,
            operation_description="User Register",
            responses={201: ProfileSerializers}
        )
       def post(self,request,*args,**kwargs):
             serializers=ProfileSerializers(data=request.data)
             print('serlizers',serializers)
             if serializers.is_valid(raise_exception=True):
                    serializers.save()
                    return Response(serializers.data, status=status.HTTP_201_CREATED)
             return Response(serializers.data,status=status.HTTP_400_BAD_REQUEST)


class StudentRegisterView(APIView):
         
         
         @swagger_auto_schema(
            request_body=UserSerializers,
            operation_description="User Register",
            responses={201: UserSerializers}
        )
         def post(self, request, format=None):
            serializer = UserSerializers(data=request.data)
            serializer.is_valid(raise_exception=True)
            user = serializer.save()
            token = get_tokens_for_user(user)
            return Response({'token':token, 'msg':'Registration Successful'}, status=status.HTTP_201_CREATED)
      
class StudentAPIView(APIView):
        @swagger_auto_schema(
            operation_description="Get all vstudents",
            responses={200: StudentSerializer(many=True)}
        )
        def get(self, request):
            students = Student.objects.all()
            serializer = StudentSerializer(students, many=True)
            return Response(serializer.data)
      
        @swagger_auto_schema(
            request_body=StudentSerializer,
            operation_description="Create a new student",
            responses={201: StudentSerializer}
        )
        def post(self,request):
                roll=str(request.data['roll'])
                # if len(roll) != 10:
                #     return Response ({'error' :"must be a 10 digit need"})
                serializer=StudentSerializer(data=request.data)
                if serializer.is_valid():
                    serializer.save()
                    return Response(serializer.data, status=status.HTTP_201_CREATED)
                return Response(serializer.data,status=status.HTTP_400_BAD_REQUEST)
        



class StudentRegisterView(APIView):
         
         
         @swagger_auto_schema(
            request_body=UserSerializers,
            operation_description="User Register",
            responses={201: UserSerializers}
        )
         def post(self, request, format=None):
            serializer = UserSerializers(data=request.data)
            serializer.is_valid(raise_exception=True)
            user = serializer.save()
            token = get_tokens_for_user(user)
            return Response({'token':token, 'msg':'Registration Successful'}, status=status.HTTP_201_CREATED)
      
class POstAPIView(APIView):
        @swagger_auto_schema(
            operation_description="Get all Post",
            responses={200: PostSerializer(many=True)}
        )
        def get(self, request):
            students = Post.objects.all()
            serializer = PostSerializer(students, many=True)
            return Response(serializer.data)
      
        @swagger_auto_schema(
            request_body=PostSerializer,
            operation_description="Create a new post",
            responses={201:PostSerializer}
        )
        def post(self,request):
                # roll=str(request.data['roll'])
                # if len(roll) != 10:
                #     return Response ({'error' :"must be a 10 digit need"})
                serializer=PostSerializer(data=request.data)
                if serializer.is_valid():
                    serializer.save()
                    return Response(serializer.data, status=status.HTTP_201_CREATED)
                return Response("message",status=status.HTTP_400_BAD_REQUEST)



class ProductCreate(APIView):
       
       @swagger_auto_schema(
            operation_description="Get all Post",
            responses={200: ProductSerializer(many=True)}
        )
       def get(self, request):
            students = Product.objects.all()
            serializer = ProductSerializer(students, many=True)
            return Response(serializer.data)
       @swagger_auto_schema(
            request_body=ProductSerializer,
            operation_description="User Register",
            responses={201: ProductSerializer}
        )
       def post(self,request,*args,**kwargs):
             serializers=ProductSerializer(data=request.data)
             print('serlizers',serializers)
             if serializers.is_valid(raise_exception=True):
                    serializers.save()
                    return Response(serializers.data, status=status.HTTP_201_CREATED)
             return Response(serializers.data,status=status.HTTP_400_BAD_REQUEST)

class CategoryCreate(APIView):
    parser_classes = (MultiPartParser, FormParser)

    @swagger_auto_schema(
        manual_parameters=[
            openapi.Parameter(
                "name", openapi.IN_FORM, type=openapi.TYPE_STRING, description="Category name"
            ),
            openapi.Parameter(
                "img", openapi.IN_FORM, type=openapi.TYPE_FILE, description="Category image"
            ),
           openapi.Parameter(
    "products", openapi.IN_FORM, type=openapi.TYPE_ARRAY,
    items=openapi.Items(type=openapi.TYPE_STRING, format="uuid"),
    description="List of product UUIDs"
)

        ],
        responses={201: CategorySerializer()},
    )
    def post(self, request):
        #If you’re working with request.data in a DRF APIView, 
        #then .setlist() will work because that’s a QueryDict.
        if isinstance(request.data.get('products'), str):
               data = request.data.copy()
               data.setlist('products', data['products'].split(','))
               print('data==========',data)

        serializer = CategorySerializer(data=data)
        serializer.is_valid(raise_exception=True)
        category = serializer.save()
        return Response(CategorySerializer(category).data, status=201)
    
#83102611-0ed7-4fed-a74a-4c9dae9965f2