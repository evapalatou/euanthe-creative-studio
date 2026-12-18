from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from testimonials.models import Testimonial


User = get_user_model()


class HomePageTests(TestCase):
    """Tests for the homepage."""

    def setUp(self):
        self.user = User.objects.create_user(
            username='testcustomer',
            email='customer@example.com',
            password='TestPassword123!'
        )

    def test_homepage_loads_successfully(self):
        """Check that the homepage returns HTTP 200."""

        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'home/index.html')

    def test_homepage_displays_approved_testimonials_only(self):
        """Check that only approved testimonials are displayed."""

        approved = Testimonial.objects.create(
            user=self.user,
            message='Excellent digital artwork!',
            rating=5,
            status='Approved'
        )

        pending = Testimonial.objects.create(
            user=self.user,
            message='This testimonial is awaiting approval.',
            rating=4,
            status='Pending'
        )

        rejected = Testimonial.objects.create(
            user=self.user,
            message='This testimonial was rejected.',
            rating=2,
            status='Rejected'
        )

        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)
        self.assertQuerySetEqual(
            response.context['testimonials'],
            [approved]
        )

        self.assertContains(response, approved.message)
        self.assertNotContains(response, pending.message)
        self.assertNotContains(response, rejected.message)


class StaticPageTests(TestCase):
    """Tests for the static pages in the home app."""

    def test_about_page_loads_successfully(self):
        response = self.client.get(reverse('about'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'home/about.html')

    def test_faq_page_loads_successfully(self):
        response = self.client.get(reverse('faq'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'home/faq.html')

    def test_privacy_policy_page_loads_successfully(self):
        response = self.client.get(reverse('privacy_policy'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            'home/privacy_policy.html'
        )
