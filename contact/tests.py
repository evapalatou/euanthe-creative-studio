from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.core import mail

from .models import ContactMessage, ContactReply


User = get_user_model()


class ContactPageTests(TestCase):
    """Tests for the public contact page."""

    def test_contact_page_loads_successfully(self):
        response = self.client.get(reverse('contact'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'contact/contact.html')

    def test_valid_contact_submission(self):
        response = self.client.post(
            reverse('contact'),
            {
                'name': 'Test Customer',
                'email': 'customer@example.com',
                'message': 'I would like more information.',
            }
        )

        self.assertRedirects(response, reverse('contact'))
        self.assertEqual(ContactMessage.objects.count(), 1)

        contact_message = ContactMessage.objects.first()

        self.assertEqual(contact_message.name, 'Test Customer')
        self.assertEqual(
            contact_message.email,
            'customer@example.com'
        )
        self.assertEqual(
            contact_message.status,
            'New'
        )

        self.assertEqual(len(mail.outbox), 2)

    def test_invalid_contact_submission(self):
        response = self.client.post(
            reverse('contact'),
            {
                'name': '',
                'email': 'invalid-email',
                'message': '',
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 0)
        self.assertEqual(len(mail.outbox), 0)


class ContactManagementTests(TestCase):
    """Tests for studio owner contact message management."""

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

        self.contact_message = ContactMessage.objects.create(
            name='Test Customer',
            email='customer@example.com',
            message='I would like information about your services.'
        )

    def test_owner_can_access_message_management(self):
        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        response = self.client.get(
            reverse('manage_contact_messages')
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            'contact/manage_contact_messages.html'
        )
        self.assertContains(response, 'Test Customer')

    def test_regular_user_cannot_access_message_management(self):
        self.client.login(
            username='testcustomer',
            password='TestPassword123!'
        )

        response = self.client.get(
            reverse('manage_contact_messages')
        )

        self.assertRedirects(response, reverse('home'))

    def test_anonymous_user_is_redirected_to_login(self):
        response = self.client.get(
            reverse('manage_contact_messages')
        )

        self.assertRedirects(
            response,
            f'/accounts/login/?next={reverse("manage_contact_messages")}'
        )

    def test_owner_can_search_contact_messages(self):
        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        response = self.client.get(
            reverse('manage_contact_messages'),
            {'q': 'Test Customer'}
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Customer')

    def test_owner_can_filter_contact_messages_by_status(self):
        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        ContactMessage.objects.create(
            name='Another Customer',
            email='another@example.com',
            message='Another enquiry.',
            status='Archived'
        )

        response = self.client.get(
            reverse('manage_contact_messages'),
            {'status': 'Archived'}
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Another Customer')
        self.assertNotContains(response, 'Test Customer')

    def test_owner_can_sort_contact_messages_oldest_first(self):
        from datetime import timedelta
        from django.utils import timezone

        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        older_message = ContactMessage.objects.create(
            name='Older Customer',
            email='older@example.com',
            message='An older enquiry.'
        )

        older_message.created_on = (
            timezone.now() - timedelta(days=1)
        )
        older_message.save(update_fields=['created_on'])

        response = self.client.get(
            reverse('manage_contact_messages'),
            {'sort': 'oldest'}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            list(response.context['contact_messages']),
            [older_message, self.contact_message]
        )


    def test_owner_can_update_contact_message_status(self):
        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        response = self.client.post(
            reverse(
                'update_contact_message_status',
                args=[self.contact_message.id]
            ),
            {'status': 'Read'}
        )

        self.assertRedirects(
            response,
            reverse('manage_contact_messages')
        )

        self.contact_message.refresh_from_db()
        self.assertEqual(self.contact_message.status, 'Read')

    def test_invalid_contact_message_status_is_rejected(self):
        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        response = self.client.post(
            reverse(
                'update_contact_message_status',
                args=[self.contact_message.id]
            ),
            {'status': 'Invalid'}
        )

        self.assertRedirects(
            response,
            reverse('manage_contact_messages')
        )

        self.contact_message.refresh_from_db()
        self.assertEqual(self.contact_message.status, 'New')

    def test_get_request_cannot_update_message_status(self):
        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        response = self.client.get(
            reverse(
                'update_contact_message_status',
                args=[self.contact_message.id]
            )
        )

        self.assertEqual(response.status_code, 405)

    def test_owner_can_reply_to_contact_message(self):
        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        response = self.client.post(
            reverse(
                'reply_to_contact_message',
                args=[self.contact_message.id]
            ),
            {'message': 'Thank you for contacting our studio.'}
        )

        self.assertRedirects(
            response,
            reverse('manage_contact_messages')
        )

        self.assertEqual(ContactReply.objects.count(), 1)

        reply = ContactReply.objects.first()

        self.assertEqual(
            reply.message,
            'Thank you for contacting our studio.'
        )
        self.assertEqual(
            reply.contact_message,
            self.contact_message
        )

        self.contact_message.refresh_from_db()
        self.assertEqual(self.contact_message.status, 'Replied')

        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(
            mail.outbox[0].to,
            ['customer@example.com']
        )

    def test_invalid_reply_is_not_saved(self):
        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        response = self.client.post(
            reverse(
                'reply_to_contact_message',
                args=[self.contact_message.id]
            ),
            {'message': ''}
        )

        self.assertRedirects(
            response,
            reverse('manage_contact_messages')
        )

        self.assertEqual(ContactReply.objects.count(), 0)
        self.assertEqual(len(mail.outbox), 0)

    def test_owner_can_delete_contact_message(self):
        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        response = self.client.post(
            reverse(
                'delete_contact_message',
                args=[self.contact_message.id]
            )
        )

        self.assertRedirects(
            response,
            reverse('manage_contact_messages')
        )

        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_get_request_cannot_delete_contact_message(self):
        self.client.login(
            username='testowner',
            password='TestPassword123!'
        )

        response = self.client.get(
            reverse(
                'delete_contact_message',
                args=[self.contact_message.id]
            )
        )

        self.assertEqual(response.status_code, 405)
        self.assertEqual(ContactMessage.objects.count(), 1)