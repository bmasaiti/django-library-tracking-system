from celery import shared_task
from .models import Loan
from django.core.mail import send_mail
from django.conf import settings


@shared_task
def send_loan_notification(loan_id):
    try:
        loan = Loan.objects.get(id=loan_id)
        member_email = loan.member.user.email
        book_title = loan.book.title
        send_mail(
            subject='Book Loaned Successfully',
            message=f'Hello {loan.member.user.username},\n\nYou have successfully loaned "{book_title}".\nPlease return it by the due date.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[member_email],
            fail_silently=False,
        )
    except Loan.DoesNotExist:
        pass

def check_overdue_loans():
    loan_books = Loan.objects.filter(is_returned=False and due_date < timezone.now().date()) 
    for book in loan_books:
        email = book.member.member_email
        book_title = book.book.title
        send_mail(
            subject='Overdue Book',
            message=f'Hello {book.member.user.username},\n\nYou have an overdue book"{book_title}".\nPlease return it by the due date.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[email],
            fail_silently=False,
        )