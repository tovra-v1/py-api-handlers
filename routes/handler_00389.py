from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00389', methods=['GET'])
	def Handler00389_get():
		return Handler00389_post()

	@app.route('/api/weakrand-01/Handler00389', methods=['POST'])
	def Handler00389_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00389" in request.form.getlist(name):
				param = name
				break

		map11647 = {}
		map11647['keyA-11647'] = 'a-Value'
		map11647['keyB-11647'] = param
		map11647['keyC'] = 'another-Value'
		bar = map11647['keyB-11647']

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00389'[13:]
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

