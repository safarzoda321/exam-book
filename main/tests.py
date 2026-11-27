from django.test import TestCase
from django.urls import reverse

from .models import Author, Book


class LibraryViewsTests(TestCase):
    def setUp(self):
        self.author = Author.objects.create(first_name='Jane', last_name='Austen', birth='1775')
        self.book = Book.objects.create(
            title='Emma', description='A novel', pages=400, price='12.50', author=self.author,
        )

    def test_all_pages_render(self):
        for name in ['home', 'author_l', 'author_creat', 'book_l', 'cread_book']:
            with self.subTest(name=name):
                self.assertEqual(self.client.get(reverse(name)).status_code, 200)
        for name in ['detail_book', 'update_book', 'delet_book']:
            with self.subTest(name=name):
                self.assertContains(self.client.get(reverse(name, args=[self.book.pk])), 'Emma')

    def test_create_author(self):
        response = self.client.post(reverse('author_creat'), {
            'first_name': 'Mark', 'last_name': 'Twain', 'birth': '1835',
        })
        self.assertRedirects(response, reverse('author_l'))
        self.assertTrue(Author.objects.filter(first_name='Mark', last_name='Twain').exists())

    def test_create_and_update_book(self):
        data = {'title': 'New book', 'description': 'Description', 'pages': 120,
                'price': '10.25', 'author': self.author.pk}
        self.assertRedirects(self.client.post(reverse('cread_book'), data), reverse('book_l'))
        created = Book.objects.get(title='New book')
        self.assertEqual(created.author, self.author)
        other = Author.objects.create(first_name='Other', last_name='Author', birth='1900')
        data.update(title='Updated book', author=other.pk)
        self.assertRedirects(
            self.client.post(reverse('update_book', args=[created.pk]), data), reverse('book_l'),
        )
        created.refresh_from_db()
        self.assertEqual(created.title, 'Updated book')
        self.assertEqual(created.author, other)
        self.assertEqual(Book.objects.count(), 2)

    def test_invalid_forms_do_not_save(self):
        for name, args in [('author_creat', []), ('cread_book', []), ('update_book', [self.book.pk])]:
            with self.subTest(name=name):
                response = self.client.post(reverse(name, args=args), {})
                self.assertEqual(response.status_code, 200)
                self.assertTrue(response.context['form'].errors)
        self.assertEqual(Author.objects.count(), 1)
        self.assertEqual(Book.objects.count(), 1)
        self.book.refresh_from_db()
        self.assertEqual(self.book.title, 'Emma')

    def test_delete_requires_post(self):
        url = reverse('delet_book', args=[self.book.pk])
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertTrue(Book.objects.filter(pk=self.book.pk).exists())
        self.assertRedirects(self.client.post(url), reverse('book_l'))
        self.assertFalse(Book.objects.filter(pk=self.book.pk).exists())

    def test_missing_books_return_404(self):
        for name in ['detail_book', 'update_book', 'delet_book']:
            with self.subTest(name=name):
                self.assertEqual(self.client.get(reverse(name, args=[99999])).status_code, 404)
