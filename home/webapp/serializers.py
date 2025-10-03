from rest_framework import serializers
from .models import *


class ProfileSerializers(serializers.ModelSerializer):
       class Meta:
             model = Profile
             fields= ['name','roll']
             
    
       def validate_name(self, data):  # Correct method name is 'validate', not 'validate_data'
        """
        Check that the blog post has a name.
        """
        print('data======',data)
        if not data:
            raise serializers.ValidationError("Profile must have a name")
        return data

       def create(self, validated_data):  # Correct argument name is 'validated_data'
        print('vaidate',validated_data)
        return Profile.objects.create(**validated_data)

class UserSerializers(serializers.ModelSerializer):
      class Meta:
            model=User
            fields=['username','password']

      def create(self, validate_data):
         return User.objects.create_user(**validate_data)
      

class StudentSerializer(serializers.ModelSerializer):
      class Meta:
            model=Student
            fields=['name','roll','user']




class PostSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Post
        fields = ['name', 'text']

    def validate(self, data):  # Correct method name is 'validate', not 'validate_data'
        """
        Check that the blog post has a name.
        """
     
        if not data.get('name'):
            raise serializers.ValidationError("Blog post must have a name")
        return data

    def create(self, validated_data):  # Correct argument name is 'validated_data'
        return Post.objects.create(**validated_data)

# class PostSerializer(serializers.Serializer):
#       name=serializers.CharField()
#       text=serializers.CharField()
#       # class Meta:
#       #       models=Post
#       #       fields=['name','text']

#       def validate_data(self, data):
#         """
#         Check that the blog post is about Django.
#         """
#         print('validayed=',data)
#         if  not  data['name']:
#             raise serializers.ValidationError("Blog post is not about Django")
#         return data
      
#       def create(self, validate_data):
#          return Post.objects.create(**validate_data)


class ProductSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Product
        fields = ['id','name', 'price']

    # def validate(self, data):  # Correct method name is 'validate', not 'validate_data'
    #     """
    #     Check that the blog post has a name.
    #     """
     
    #     if not data.get('name'):
    #         raise serializers.ValidationError("Blog post must have a name")
    #     return data

    def create(self, validated_data):  # Correct argument name is 'validated_data'
        return Product.objects.create(**validated_data)


class CategorySerializer(serializers.ModelSerializer):
    products =  products = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(),
        many=True
    )

    class Meta:
        model = Category
        fields = ["name", "img", "products"]

    # def  to_internal_value(self,data):
    #       print('okkkk=================')
    #       if isinstance(data.get('products'), str):
    #            data = data.copy()
    #            data.setlist('products', data['products'].split(','))
    #       return super().to_internal_value(data)
          
 
    def create(self, validated_data):
        products_data = validated_data.pop("products", [])
        # print('dddddddddddd',products_data)
        category = Category.objects.create(**validated_data)
        category.products.set(products_data)
        return category
