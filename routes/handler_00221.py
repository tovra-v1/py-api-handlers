from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00221', methods=['GET'])
	def Handler00221_get():
		return Handler00221_post()

	@app.route('/api/weakrand-00/Handler00221', methods=['POST'])
	def Handler00221_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00221")
		param = ""
		if values:
			param = values[0]

		map69991 = {}
		map69991['keyA-69991'] = 'a-Value'
		map69991['keyB-69991'] = param
		map69991['keyC'] = 'another-Value'
		bar = map69991['keyB-69991']

		import random
		import base64
		from helpers.utils import mysession

		num = 'Handler00221'[13:]
		user = f'Barbara{num}'
		cookie = f'rememberMe{num}'
		value = str(base64.b64encode(random.randbytes(32)))

		if cookie in mysession and request.cookies.get(cookie) == mysession[cookie]:
			RESPONSE += (
				f'Welcome back: {user}<br/>'
			)
		else:
			mysession[cookie] = value
			RESPONSE += (
				f'{user} has been remembered with cookie: '
				f'{cookie} whose value is: {mysession[cookie]}<br/>'
			)

		return RESPONSE

