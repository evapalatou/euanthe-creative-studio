from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.utils import timezone

from .models import Testimonial


User = get_user_model()


class TestimonialSubmissionTests(TestCase):
    """Tests for customer testimonial submissions."""

    def setUp(self):
        self.user = User.objects.create_user(
            username='testcustomer',
            email='customer@example.com',
            password='TestPassword123!'
        )

    def test_submit_page_requires_login(self):
        response = self.client.get(
            reverse('submit_testimonial')
        )

        self.assertRedirects(
            response,
            f'/accounts/login/?next={reverse("submit_testimonial")}'
        )

    def test_logged_in_customer_can_access_submit_page(self):
        self.client.login(
            username='testcustomer',
            password='TestPassword123!'
        )

        response = self.client.get(
            reverse('submit_testimonial')
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            'testimonials/submit_testimonial.html'
        )

    def test_customer_can_submit_testimonial(self):
        self.client.login(
            username='testcustomer',
            password='TestPassword123!'
        )

        response = self.client.post(
            reverse('submit_testimonial'),
            {
                'message': 'I love the digital artwork!',
                'rating': 5,
            }
        )

        self.assertRedirects(response, reverse('home'))
        self.assertEqual(Testimonial.objects.count(), 1)

        testimonial = Testimonial.objects.first()

        self.assertEqual(testimonial.user, self.user)
        self.assertEqual(
            testimonial.message,
            'I love the digital artwork!'
        )
        self.assertEqual(testimonial.rating, 5)
        self.assertEqual(testimonial.status, 'Pending')

    def test_invalid_testimonial_is_not_saved(self):
        self.client.login(
            username='testcustomer',
            password='TestPassword123!'
        )

        response = self.client.post(
            reverse('submit_testimonial'),
            {
                'message': '',
                'rating': 5,
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Testimonial.objects.count(), 0)

    def test_rating_above_five_is_rejected(self):
        self.client.login(
            username='testcustomer',
            password='TestPassword123!'
        )

        response = self.client.post(
            reverse('submit_testimonial'),
            {
                'message': 'A test testimonial.',
                'rating': 6,
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Testimonial.objects.count(), 0)


class TestimonialManagementTests(TestCase):
    """Tests for studio owner testimonial management."""

    def setUp(self):
        self.owner = User.objects.create_superuser(
            username='testowner',
            email='owner@example.com',
            password='TestPassword123!'
        )

        self.customer = User.objects.create_user(
            username='testcustomer',
            email='customer@example.com',
            password='TestPassword123!'
        )

        self.testimonial = Testimonial.objects.create(
            user=self.customer,
            message='I love the digital artwork!',
            rating=5,
            status='Pending'
        )

    def test_owner_can_access_testimonial_management(self):
        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        response = self.client.get(
            reverse('manage_testimonials')
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            'testimonials/manage_testimonials.html'
        )
        self.assertContains(response, 'I love the digital artwork!')

    def test_regular_user_cannot_access_management(self):
        self.client.login(
            username='testcustomer',
            password='TestPassword123!'
        )

        response = self.client.get(
            reverse('manage_testimonials')
        )

        self.assertRedirects(response, reverse('home'))

    def test_anonymous_user_is_redirected_to_login(self):
        response = self.client.get(
            reverse('manage_testimonials')
        )

        self.assertRedirects(
            response,
            f'/accounts/login/?next={reverse("manage_testimonials")}'
        )

    def test_owner_can_search_testimonials(self):
        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        response = self.client.get(
            reverse('manage_testimonials'),
            {'q': 'digital artwork'}
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'I love the digital artwork!')

    def test_owner_can_filter_testimonials_by_status(self):
        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        Testimonial.objects.create(
            user=self.customer,
            message='Another testimonial.',
            rating=4,
            status='Approved'
        )

        response = self.client.get(
            reverse('manage_testimonials'),
            {'status': 'Approved'}
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Another testimonial.')
        self.assertNotContains(
            response,
            'I love the digital artwork!'
        )

    def test_owner_can_sort_testimonials_oldest_first(self):
        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        older_testimonial = Testimonial.objects.create(
            user=self.customer,
            message='An older testimonial.',
            rating=4,
            status='Pending'
        )

        older_testimonial.created_on = (
            timezone.now() - timedelta(days=1)
        )
        older_testimonial.save(update_fields=['created_on'])

        response = self.client.get(
            reverse('manage_testimonials'),
            {'sort': 'oldest'}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            list(response.context['testimonials']),
            [older_testimonial, self.testimonial]
        )

    def test_owner_can_approve_testimonial(self):
        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        response = self.client.post(
            reverse(
                'update_testimonial_status',
                args=[self.testimonial.id]
            ),
            {'status': 'Approved'}
        )

        self.assertRedirects(
            response,
            reverse('manage_testimonials')
        )

        self.testimonial.refresh_from_db()
        self.assertEqual(self.testimonial.status, 'Approved')

    def test_owner_can_reject_testimonial(self):
        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        response = self.client.post(
            reverse(
                'update_testimonial_status',
                args=[self.testimonial.id]
            ),
            {'status': 'Rejected'}
        )

        self.assertRedirects(
            response,
            reverse('manage_testimonials')
        )

        self.testimonial.refresh_from_db()
        self.assertEqual(self.testimonial.status, 'Rejected')

    def test_invalid_testimonial_status_is_rejected(self):
        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        response = self.client.post(
            reverse(
                'update_testimonial_status',
                args=[self.testimonial.id]
            ),
            {'status': 'Pending'}
        )

        self.assertRedirects(
            response,
            reverse('manage_testimonials')
        )

        self.testimonial.refresh_from_db()
        self.assertEqual(self.testimonial.status, 'Pending')

    def test_owner_can_delete_testimonial(self):
        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        response = self.client.post(
            reverse(
                'delete_testimonial',
                args=[self.testimonial.id]
            )
        )

        self.assertRedirects(
            response,
            reverse('manage_testimonials')
        )

        self.assertEqual(Testimonial.objects.count(), 0)

    def test_regular_user_cannot_delete_testimonial(self):
        self.client.login(
            username='testcustomer',
            password='TestPassword123!'
        )

        response = self.client.post(
            reverse(
                'delete_testimonial',
                args=[self.testimonial.id]
            )
        )

        self.assertRedirects(response, reverse('home'))
        self.assertEqual(Testimonial.objects.count(), 1)

    def test_get_request_cannot_delete_testimonial(self):
        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        response = self.client.get(
            reverse(
                'delete_testimonial',
                args=[self.testimonial.id]
            )
        )

        self.assertEqual(response.status_code, 405)
        self.assertEqual(Testimonial.objects.count(), 1)