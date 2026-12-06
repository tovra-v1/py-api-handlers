from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00866', methods=['GET'])
	def Handler00866_get():
		return Handler00866_post()

	@app.route('/api/weakrand-02/Handler00866', methods=['POST'])
	def Handler00866_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00866")
		if not param:
			param = ""

		string67935 = 'help'
		string67935 += param
		string67935 += 'snapes on a plane'
		bar = string67935[4:-17]

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00866'[13:]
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

