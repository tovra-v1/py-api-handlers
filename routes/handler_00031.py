from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00031', methods=['GET'])
	def Handler00031_get():
		response = make_response(render_template('web/weakrand-00/Handler00031.html'))
		response.set_cookie('Handler00031', 'whatever',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00031_post()

	@app.route('/api/weakrand-00/Handler00031', methods=['POST'])
	def Handler00031_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00031", "noCookieValueSupplied"))

		bar = ''
		if param:
			bar = param.split(' ')[0]

		import random
		from helpers.utils import mysession

		num = 'Handler00031'[13:]
		user = f'Isaac{num}'
		cookie = f'rememberMe{num}'
		value = str(random.randint(0, 2**32))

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

