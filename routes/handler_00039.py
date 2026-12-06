from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00039', methods=['GET'])
	def Handler00039_get():
		response = make_response(render_template('web/weakrand-00/Handler00039.html'))
		response.set_cookie('Handler00039', 'whatever',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00039_post()

	@app.route('/api/weakrand-00/Handler00039', methods=['POST'])
	def Handler00039_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00039", "noCookieValueSupplied"))

		import configparser
		
		bar = 'safe!'
		conf14254 = configparser.ConfigParser()
		conf14254.add_section('section14254')
		conf14254.set('section14254', 'keyA-14254', 'a_Value')
		conf14254.set('section14254', 'keyB-14254', param)
		bar = conf14254.get('section14254', 'keyA-14254')

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00039'[13:]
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

