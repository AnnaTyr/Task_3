BASE_URL = 'https://stellarburgers.education-services.ru'
API_URL = '/api'
ORDERS_URL = {
    'create': '/orders',
    'get_all': '/orders/all',

}
FORGOT_PASSWORD_URL = '/forgot-password'
AUTH_URL = {
    'register': '/auth/register',
    'login': '/auth/login',
    'logout': '/auth/logout',
    'token': '/auth/token',
    'user_data': '/auth/user'
}
INGREDIENTS_URL = '/ingredients'
ORDER_HISTORY_URL = '/order-history'
ACCOUNT_URLS = {
    'account': '/account',
    'profile': '/account/profile'
}
LOGIN_URL = '/login'
RESET_URL = '/reset-password'
FEED_URL = '/feed'

URL_USER = BASE_URL + API_URL + AUTH_URL['user_data']
URL_CREATE_USER = BASE_URL + API_URL + AUTH_URL['register']
URL_INGREDIENTS = BASE_URL + API_URL + INGREDIENTS_URL
URL_CREATE_ORDER = BASE_URL + API_URL + ORDERS_URL['create']
URL_LOGIN_API = BASE_URL + API_URL + AUTH_URL['login']

