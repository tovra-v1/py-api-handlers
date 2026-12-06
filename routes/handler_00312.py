from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00312', methods=['GET'])
	def Handler00312_get():
		return Handler00312_post()

	@app.route('/api/weakrand-01/Handler00312', methods=['POST'])
	def Handler00312_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00312")
		if not param:
			param = ""

		import helpers.utils
		bar = helpers.utils.escape_for_html(param)

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00312'[13:]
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

