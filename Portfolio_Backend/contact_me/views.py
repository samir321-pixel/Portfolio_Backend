from django.shortcuts import render
from rest_framework import generics, status
from .serializers import *
from .models import *
from rest_framework.response import Response
from django.core.mail import send_mail
from Portfolio_Backend.settings import EMAIL_HOST_USER
from django.template.loader import render_to_string


class ViewerPostView(generics.CreateAPIView):
    queryset = viewer.objects.all()
    serializer_class = ViewerSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=self.request.data)
        if serializer.is_valid(raise_exception=True):
            name = serializer.validated_data.get('name')
            subject = serializer.validated_data.get('subject')
            phone = serializer.validated_data.get('phone')
            message = serializer.validated_data.get('message')
            email = serializer.validated_data.get('email')
            data = serializer.save()
            msg_html = render_to_string('message.html',
                                        {'name': name, 'subject': subject, 'phone': phone, 'message': message,
                                         'email': email, 'date': data.date})
            email_message = ""
            send_mail(subject, email_message, EMAIL_HOST_USER, [email], html_message=msg_html)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_406_NOT_ACCEPTABLE)
