from django.test import TestCase
from django.urls import reverse

from .models import Book

class BookTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.book = Book.objects.create(
            title = 'Test Book',
            subtitle = 'Test Subtitle',
            author = 'Test Author',
            isbn13 = '1111111111111'
        )

    def test_book_content(self):
        self.assertEqual(self.book.title, 'Test Book')
        self.assertEqual(self.book.subtitle, 'Test Subtitle')
        self.assertEqual(self.book.author, 'Test Author')
        self.assertEqual(self.book.isbn13, '1111111111111')

    def test_book_list_view(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Book')
        self.assertTemplateUsed(response, 'books/book_list.html')
