from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00569', methods=['GET'])
	def Handler00569_get():
		return Handler00569_post()

	@app.route('/api/weakrand-01/Handler00569', methods=['POST'])
	def Handler00569_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00569")
		
		if headers:
			param = headers[0]

		import configparser
		
		bar = 'safe!'
		conf28566 = configparser.ConfigParser()
		conf28566.add_section('section28566')
		conf28566.set('section28566', 'keyA-28566', 'a_Value')
		conf28566.set('section28566', 'keyB-28566', param)
		bar = conf28566.get('section28566', 'keyA-28566')

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00569'[13:]
		user = f'SafeTheo{num}'
		cookie = f'rememberMe{num}'
		value = secrets.token_hex(32)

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

