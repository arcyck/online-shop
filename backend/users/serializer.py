from utils.dynamic_serializers import DynamicFieldsModelSerializer
from django.contrib.auth.models import User as AuthUser

class AuthUserSerializer(DynamicFieldsModelSerializer):
    
    class Meta:
        model = AuthUser
        fields = ('id','first_name','last_name', 'email', 'password', 'is_active')
        extra_kwargs = {'password':{'write_only': True}}

    def create(self, validated_data):
        auth_user = AuthUser.objects.create_user(
            email=validated_data['email'],
            username=validated_data['email'],
            first_name=validated_data['first_name'],
            last_name=validated_data['last_name']
        )
        auth_user.is_active = True
        auth_user.set_password(validated_data['password'])
        auth_user.save()
        return auth_user