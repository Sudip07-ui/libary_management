from django.db import models


class Book(models.Model):
    book_number = models.IntegerField(unique=True)
    book_name = models.CharField(max_length=200)
    total_count = models.PositiveIntegerField()

    def __str__(self):
        return self.book_name


class BorrowLog(models.Model):
    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name='borrow_logs'
    )

    borrower_name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()

    issue_date = models.DateTimeField(auto_now_add=True)

    returned = models.BooleanField(default=False)

    def __str__(self):
        return self.borrower_name