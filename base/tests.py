from django.contrib.staticfiles import finders
from django.test import SimpleTestCase


class HomePageTests(SimpleTestCase):
    def test_page_and_assets(self):
        response = self.client.get('/')
        self.assertContains(response, 'Ananya Yadav')
        for path in ('css/style.css', 'images/mypic.jpg', 'pdf/Ananya_Yadav_Resume.pdf'):
            self.assertIsNotNone(finders.find(path), path)
