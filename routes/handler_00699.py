from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00699', methods=['GET'])
	def Handler00699_get():
		return Handler00699_post()

	@app.route('/api/weakrand-02/Handler00699', methods=['POST'])
	def Handler00699_post():
		RESPONSE = ""

		param = request.args.get("Handler00699")
		if not param:
			param = ""

		map61685 = {}
		map61685['keyA-61685'] = 'a-Value'
		map61685['keyB-61685'] = param
		map61685['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map61685['keyB-61685']
		bar = map61685['keyA-61685']

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00699'[13:]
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

