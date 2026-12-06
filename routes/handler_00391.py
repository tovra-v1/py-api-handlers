from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00391', methods=['GET'])
	def Handler00391_get():
		return Handler00391_post()

	@app.route('/api/weakrand-01/Handler00391', methods=['POST'])
	def Handler00391_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00391" in request.form.getlist(name):
				param = name
				break

		import configparser
		
		bar = 'safe!'
		conf2310 = configparser.ConfigParser()
		conf2310.add_section('section2310')
		conf2310.set('section2310', 'keyA-2310', 'a_Value')
		conf2310.set('section2310', 'keyB-2310', param)
		bar = conf2310.get('section2310', 'keyA-2310')

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00391'[13:]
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

