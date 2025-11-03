from rest_framework import serializers
from .models import Employee, Vote


class EmployeeRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = Employee
        fields = ('username', 'email', 'password', 'department')

    def create(self, validated_data):
        password = validated_data.pop('password')
        employee = Employee(**validated_data)
        employee.set_password(password)
        employee.save()
        return employee


class VoteSerializer(serializers.ModelSerializer):
    employee = serializers.HiddenField(default=serializers.CurrentUserDefault())
    menu = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Vote
        fields = ['id', 'employee', 'menu', 'created_at']

    def validate(self, data):
        employee = self.context['request'].user
        menu = self.context.get('menu')
        if Vote.objects.filter(employee=employee, menu=menu).exists():
            raise serializers.ValidationError("You have already voted for this menu.")
        data['menu'] = menu
        return data
