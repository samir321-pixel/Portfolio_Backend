from django.shortcuts import render
from rest_framework import generics, status
from .serializers import *
from .models import *
from rest_framework.response import Response
from django.core.mail import send_mail
from Portfolio_Backend.settings import EMAIL_HOST_USER
from django.template.loader import render_to_string
from django.core.exceptions import ObjectDoesNotExist


class ViewerCounterView(generics.ListAPIView):
    queryset = ViewerCounter.objects.all()
    serializer_class = ViewerCountSerializer

    def list(self, request, *args, **kwargs):
        try:
            if self.get_queryset():
                data = ViewerCounter.objects.get(id=1)
                data.count = data.count + 1
                data.save()
            else:
                ViewerCounter.objects.create(count=1)
            serializer = self.get_serializer(self.get_queryset(), many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"DOES_NOT_EXIST": "Does not exist"}, status=status.HTTP_404_NOT_FOUND)


class ViewerPostView(generics.CreateAPIView):
    queryset = viewer.objects.all()
    serializer_class = ViewerSerializer

    def create(self, request, *args, **kwargs):
        if self.request.data:
            print(True)
        else:
            print(False)
        serializer = self.get_serializer(data=self.request.data)
        if serializer.is_valid(raise_exception=True):
            name = serializer.validated_data.get('name')
            subject = serializer.validated_data.get('subject')
            phone = serializer.validated_data.get('phone')
            message = serializer.validated_data.get('message')
            email = serializer.validated_data.get('email')
            data = serializer.save()

            email_message = ""
            try:
                counter_query = ViewerCounter.objects.get(id=1)
                count = counter_query.count
            except ObjectDoesNotExist:
                count = "Error in counting"
            msg_html = render_to_string('message.html',
                                        {'name': name, 'subject': subject, 'phone': phone, 'message': message,
                                         'email': email, 'date': data.date, 'count': count})
            send_mail(subject, email_message, EMAIL_HOST_USER, [email], html_message=msg_html)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_406_NOT_ACCEPTABLE)
