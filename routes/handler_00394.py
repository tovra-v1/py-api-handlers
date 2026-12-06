from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00394', methods=['GET'])
	def Handler00394_get():
		return Handler00394_post()

	@app.route('/api/weakrand-01/Handler00394', methods=['POST'])
	def Handler00394_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00394" in request.form.getlist(name):
				param = name
				break

		possible = "ABC"
		guess = possible[0]
		
		match guess:
			case 'A':
				bar = param
			case 'B':
				bar = 'bob'
			case 'C' | 'D':
				bar = param
			case _:
				bar = 'bob\'s your uncle'

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00394'[13:]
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

