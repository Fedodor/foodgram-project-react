from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

from recipes.models import Ingredient, Recipe, RecipeIngredient, ShoppingCart


class RecipeAPITests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        users = get_user_model().objects
        cls.author = users.create(username='chef', email='chef@example.org')
        cls.reader = users.create(username='reader', email='reader@example.org')
        cls.recipe = Recipe.objects.create(
            name='Soup', author=cls.author, text='Mix', cooking_time=5
        )

    def test_only_author_can_delete_recipe(self):
        path = f'/api/recipes/{self.recipe.pk}/'
        self.client.force_authenticate(self.reader)
        self.assertEqual(self.client.delete(path).status_code, 403)
        self.assertTrue(Recipe.objects.filter(pk=self.recipe.pk).exists())
        self.client.force_authenticate(self.author)
        self.assertEqual(self.client.delete(path).status_code, 204)

    def test_cart_requires_authentication(self):
        response = self.client.get('/api/recipes/download_shopping_cart/')
        self.assertEqual(response.status_code, 401)

    def test_cart_sums_quantities_and_excludes_other_users(self):
        salt = Ingredient.objects.create(name='Соль', measurement_unit='г')
        for amount, owner in [(2, self.reader), (3, self.reader), (7, self.author)]:
            recipe = Recipe.objects.create(
                name=f'Soup {amount}', author=self.author, text='Mix',
                cooking_time=5,
            )
            RecipeIngredient.objects.create(
                ingredient=salt, recipe=recipe, amount=amount
            )
            ShoppingCart.objects.create(user=owner, recipe=recipe)
        self.client.force_authenticate(self.reader)
        response = self.client.get('/api/recipes/download_shopping_cart/')
        self.assertEqual(response.status_code, 200)
        self.assertIn('shopping_cart.txt', response['Content-Disposition'])
        self.assertEqual(response.content.decode(), 'Соль: 5 г')


class AuthenticationTests(APITestCase):
    def test_registration_login_and_token_revocation(self):
        credentials = {'email': 'new@example.org', 'password': 'Tasty-Soup-912!'}
        response = self.client.post('/api/users/', {
            **credentials, 'username': 'newchef',
            'first_name': 'New', 'last_name': 'Chef',
        }, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertNotIn('password', response.data)

        response = self.client.post('/api/auth/token/login/', credentials,
                                    format='json')
        self.assertEqual(response.status_code, 200)
        self.client.credentials(
            HTTP_AUTHORIZATION='Token ' + response.data['auth_token']
        )
        profile = self.client.get('/api/users/me/')
        self.assertEqual(profile.status_code, 200)
        self.assertEqual(profile.data['email'], credentials['email'])

        logout = self.client.post('/api/auth/token/logout/')
        self.assertEqual(logout.status_code, 204)
        self.assertEqual(self.client.get('/api/users/me/').status_code, 401)
