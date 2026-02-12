# TOPIC :Django Signals
# Q1)
# answer: by default,django signals are executed synchronously.
# code for verification
import time
from django.dispatch import receiver


@receiver(custom_signal,weak=False)
def next_signal(sender,**kwargs):
  time.sleep(10)
  print(f"signal 2 received from Sender: {sender}, Data: {kwargs}")
  return(345*45)

@receiver(custom_signal,weak=False)
def my_signal_receiver(sender,**kwargs):
  time.sleep(5)
  print(f"signal 1 received from Sender: {sender}, Data: {kwargs}")
  return(2*3)

#   [(<function myapp.signals.next_signal(sender, **kwargs)>, 15525),
#  (<function myapp.signals.my_signal_receiver(sender, **kwargs)>, 6)]

# Q2)
# answer:django signals run in the same thread as the caller
# code for verification
@receiver(custom_signal,weak=False)
def next_signal(sender,**kwargs):
  thread_name=threading.current_thread().name
  print(f"signal 2 received from Sender: {sender}, Data: {kwargs} ,Running in the thread called {thread_name}")
# # @receiver(custom_signal,weak=False)

from signals import custom_signal

import threading

# print(f"sender's thread is {threading.current_thread().name}")

custom_signal.send(sender="command prompt",message="hi,receiver calling")

# Q3)
# ans:django signals run in the same database transaction as the caller
# code for verification:

from .signals import custom_signals
custom_signals.send(sender="command Prompt",message="Hello from the shell")
from django.http import HttpResponse
from .models import Student,Teacher
def home(request):
  

 student = Student.objects.get(name="jay")
 
 teacher = Teacher.objects.get(Tname="sneha")
 print('student balance :',student.balance,'teacher balance :',teacher.Tbalance)
 print("student balance + teacher balance(before signal ) :",student.balance+teacher.Tbalance)
 student.balance-=50
 student.save() 
 teacher.Tbalance += 50
 print('student balance :',student.balance,'teacher balance :',teacher.Tbalance)
 print("student balance + teacher balance(after signal) :",student.balance+teacher.Tbalance)
 return HttpResponse(f"jay")

@receiver(post_save, sender=Student)
def update_signal(sender,instance, created,**kwargs):
# Example: update a specific teacher by name
 teacher = Teacher.objects.get(Tname='sneha')
 student = Student.objects.get(name="jay")
 print(teacher.Tbalance,"and",student.balance)


# <END OF TOPIC Django signals>


# TOPIC :Custom Classes in python

# Code for task:

class Rectangle:
 
  def __init__(self,length:int,width:int,len:str,wid:str):
    self.length=length
    self.width=width
    self.len=len
    self.wid=wid
  def iter(self):
    yield{self.len,self.length}
    yield{self.wid,self.width}


obj=Rectangle(10,30,"length :","width :")
for a in obj.iter():
  print(a)