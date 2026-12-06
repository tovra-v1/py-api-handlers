from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler01058', methods=['GET'])
	def Handler01058_get():
		return Handler01058_post()

	@app.route('/api/weakrand-03/Handler01058', methods=['POST'])
	def Handler01058_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf25327 = configparser.ConfigParser()
		conf25327.add_section('section25327')
		conf25327.set('section25327', 'keyA-25327', 'a-Value')
		conf25327.set('section25327', 'keyB-25327', param)
		bar = conf25327.get('section25327', 'keyB-25327')

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler01058'[13:]
		user = f'SafeTruman{num}'
		cookie = f'rememberMe{num}'
		value = secrets.token_urlsafe(32)

		if cookie in mysession and request.cookies.get(cookie) == mysession[cookie]:
			RESPONSE += (
				f'Welcome back: {user}<br/>'
			)
		else:
			mysession[cookie] = value
			RESPONSE += (
				f'{user} has been remembered with cookie:'
				f'{cookie} whose value is: {mysession[cookie]}<br/>'
			)

		return RESPONSE

