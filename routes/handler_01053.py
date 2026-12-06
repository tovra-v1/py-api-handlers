from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler01053', methods=['GET'])
	def Handler01053_get():
		return Handler01053_post()

	@app.route('/api/weakrand-03/Handler01053', methods=['POST'])
	def Handler01053_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf78986 = configparser.ConfigParser()
		conf78986.add_section('section78986')
		conf78986.set('section78986', 'keyA-78986', 'a-Value')
		conf78986.set('section78986', 'keyB-78986', param)
		bar = conf78986.get('section78986', 'keyB-78986')

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler01053'[13:]
		user = f'SafeToby{num}'
		cookie = f'rememberMe{num}'
		value = base64.b64encode(secrets.token_bytes(32))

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

