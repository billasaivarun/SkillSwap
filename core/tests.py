import json
from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from core.models import Profile


class SkillValidationTests(TestCase):
    """
    Tests for minimum skill name length and case-insensitive duplicate
    prevention on the Edit Profile page.
    """

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser', password='pass1234!', email='test@example.com'
        )
        Profile.objects.create(user=self.user)
        self.client.login(username='testuser', password='pass1234!')
        self.url = reverse('edit_profile')

    def _post(self, teach=None, learn=None):
        return self.client.post(self.url, {
            'bio': '',
            'location': '',
            'teach_skills': json.dumps(teach or []),
            'learn_skills': json.dumps(learn or []),
        })

    # ------------------------------------------------------------------ #
    # Minimum length                                                       #
    # ------------------------------------------------------------------ #

    def test_single_char_teach_skill_is_rejected(self):
        r = self._post(teach=['A'])
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'at least 2 characters')

    def test_single_char_learn_skill_is_rejected(self):
        r = self._post(learn=['Z'])
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'at least 2 characters')

    def test_empty_string_skill_is_rejected(self):
        r = self._post(teach=[''])
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'at least 2 characters')

    def test_whitespace_only_skill_is_rejected(self):
        r = self._post(teach=['   '])
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'at least 2 characters')

    def test_two_char_skill_is_accepted(self):
        r = self._post(teach=['Go'])
        self.assertRedirects(r, reverse('my_profile'))

    # ------------------------------------------------------------------ #
    # Duplicate prevention                                                 #
    # ------------------------------------------------------------------ #

    def test_exact_case_duplicate_teach_is_rejected(self):
        r = self._post(teach=['Python', 'Python'])
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'Duplicates are not allowed')

    def test_case_insensitive_duplicate_teach_is_rejected(self):
        r = self._post(teach=['Java', 'java'])
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'Duplicates are not allowed')

    def test_mixed_case_duplicate_teach_is_rejected(self):
        r = self._post(teach=['Python', 'PYTHON'])
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'Duplicates are not allowed')

    def test_exact_case_duplicate_learn_is_rejected(self):
        r = self._post(learn=['SQL', 'SQL'])
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'Duplicates are not allowed')

    def test_case_insensitive_duplicate_learn_is_rejected(self):
        r = self._post(learn=['Rust', 'rust'])
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'Duplicates are not allowed')

    # ------------------------------------------------------------------ #
    # Happy path                                                           #
    # ------------------------------------------------------------------ #

    def test_valid_skills_are_saved(self):
        r = self._post(teach=['Python', 'Django'], learn=['Rust', 'Go'])
        self.assertRedirects(r, reverse('my_profile'))
        self.user.profile.refresh_from_db()
        self.assertEqual(set(self.user.profile.teach_skills), {'Python', 'Django'})
        self.assertEqual(set(self.user.profile.learn_skills), {'Rust', 'Go'})

    def test_same_skill_in_teach_and_learn_is_allowed(self):
        # "Python" in both lists is valid — they are independent
        r = self._post(teach=['Python'], learn=['Python'])
        self.assertRedirects(r, reverse('my_profile'))

    def test_bio_and_location_saved_alongside_skills(self):
        r = self.client.post(self.url, {
            'bio': 'Hello world',
            'location': 'London',
            'teach_skills': json.dumps(['Django']),
            'learn_skills': json.dumps(['Rust']),
        })
        self.assertRedirects(r, reverse('my_profile'))
        self.user.profile.refresh_from_db()
        self.assertEqual(self.user.profile.bio, 'Hello world')
        self.assertEqual(self.user.profile.location, 'London')

    def test_invalid_skills_do_not_wipe_existing_data(self):
        # Pre-populate profile with valid skills
        self.user.profile.teach_skills = ['Existing Skill']
        self.user.profile.save()
        # Now submit a bad payload
        self._post(teach=['X'])
        self.user.profile.refresh_from_db()
        # Original data must be intact
        self.assertEqual(self.user.profile.teach_skills, ['Existing Skill'])
