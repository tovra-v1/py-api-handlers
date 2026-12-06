from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00027', methods=['GET'])
	def Handler00027_get():
		response = make_response(render_template('web/weakrand-00/Handler00027.html'))
		response.set_cookie('Handler00027', 'whatever',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00027_post()

	@app.route('/api/weakrand-00/Handler00027', methods=['POST'])
	def Handler00027_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00027", "noCookieValueSupplied"))

		map18384 = {}
		map18384['keyA-18384'] = 'a-Value'
		map18384['keyB-18384'] = param
		map18384['keyC'] = 'another-Value'
		bar = map18384['keyB-18384']

		import random
		import base64
		from helpers.utils import mysession

		num = 'Handler00027'[13:]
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

