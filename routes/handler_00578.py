from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00578', methods=['GET'])
	def Handler00578_get():
		return Handler00578_post()

	@app.route('/api/weakrand-01/Handler00578', methods=['POST'])
	def Handler00578_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00578")
		
		if headers:
			param = headers[0]

		map38971 = {}
		map38971['keyA-38971'] = 'a-Value'
		map38971['keyB-38971'] = param
		map38971['keyC'] = 'another-Value'
		bar = map38971['keyB-38971']

		import random
		from helpers.utils import mysession

		num = 'Handler00578'[13:]
		user = f'SafeRandall{num}'
		cookie = f'rememberMe{num}'
		value = str(random.SystemRandom().random())[2:]

		if cookie in mysession and request.cookies.get(cookie) == mysession[cookie]:
			RESPONSE += (
				f'Welcome back: {user}<br/>'
			)
		else:
			mysession[cookie] = value
			RESPONSE += (
				f'{user} has been remembered with cookie: '
				f'{cookie} whose value is: {mysession[cookie]}<br/>'
			)

		return RESPONSE

