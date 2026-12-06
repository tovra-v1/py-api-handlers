from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00121', methods=['GET'])
	def Handler00121_get():
		return Handler00121_post()

	@app.route('/api/weakrand-00/Handler00121', methods=['POST'])
	def Handler00121_post():
		RESPONSE = ""

		param = request.form.get("Handler00121")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf68097 = configparser.ConfigParser()
		conf68097.add_section('section68097')
		conf68097.set('section68097', 'keyA-68097', 'a-Value')
		conf68097.set('section68097', 'keyB-68097', param)
		bar = conf68097.get('section68097', 'keyB-68097')

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00121'[13:]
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

