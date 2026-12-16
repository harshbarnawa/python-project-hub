from tempfile import TemporaryDirectory
from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from .models import Project


class ProjectWorkflowTests(TestCase):
    def setUp(self):
        self.media = TemporaryDirectory()
        self.addCleanup(self.media.cleanup)
        override = override_settings(MEDIA_ROOT=self.media.name)
        override.enable()
        self.addCleanup(override.disable)
        self.student = User.objects.create_user('ROLL001', password='TestPass123!')
        self.other = User.objects.create_user('ROLL002', password='TestPass123!')
        self.teacher = User.objects.create_user('teacher', password='TestPass123!', is_staff=True)

    def upload(self):
        return self.client.post(reverse('submit_project'), {
            'title': 'Demo', 'github_url': 'https://github.com/example/demo',
            'presentation': SimpleUploadedFile('demo.pptx', b'test file'),
        })

    def test_submission_and_review(self):
        self.client.force_login(self.student)
        self.assertRedirects(self.upload(), reverse('student_dashboard'))
        project = Project.objects.get()
        self.assertEqual(project.status, 'unchecked')
        self.assertEqual(project.student, self.student)
        self.assertEqual(self.client.post(reverse('review_project', args=[project.pk]), {'status': 'checked'}).status_code, 403)
        self.client.force_login(self.teacher)
        self.assertContains(self.client.get(reverse('teacher_dashboard')), 'ROLL001')
        self.assertEqual(self.client.get(reverse('download_ppt', args=[project.pk])).status_code, 200)
        self.assertRedirects(self.client.post(reverse('review_project', args=[project.pk]), {'status': 'checked'}), reverse('teacher_dashboard'))
        project.refresh_from_db()
        self.assertEqual(project.status, 'checked')
        self.client.force_login(self.student)
        self.assertContains(self.client.get(reverse('student_dashboard')), 'Checked')
        self.client.force_login(self.other)
        self.assertNotContains(self.client.get(reverse('student_dashboard')), 'Demo')
        self.assertEqual(self.client.get(reverse('download_ppt', args=[project.pk])).status_code, 403)

    def test_student_cannot_use_teacher_login(self):
        response = self.client.post(reverse('teacher_login'), {'username': 'ROLL001', 'password': 'TestPass123!'})
        self.assertContains(response, 'correct login page')
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_bad_upload(self):
        self.client.force_login(self.student)
        response = self.client.post(reverse('submit_project'), {
            'title': 'Demo', 'github_url': 'https://example.com/user/repo',
            'presentation': SimpleUploadedFile('demo.exe', b'bad'),
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Project.objects.exists())
