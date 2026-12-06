from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00864', methods=['GET'])
	def Handler00864_get():
		return Handler00864_post()

	@app.route('/api/weakrand-02/Handler00864', methods=['POST'])
	def Handler00864_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00864")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf5042 = configparser.ConfigParser()
		conf5042.add_section('section5042')
		conf5042.set('section5042', 'keyA-5042', 'a-Value')
		conf5042.set('section5042', 'keyB-5042', param)
		bar = conf5042.get('section5042', 'keyB-5042')

		import secrets
		from helpers.utils import mysession

		num = 'Handler00864'[13:]
		user = f'SafeRicky{num}'
		cookie = f'rememberMe{num}'
		value = str(secrets.randbits(32))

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

