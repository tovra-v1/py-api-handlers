from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00053', methods=['GET'])
	def Handler00053_get():
		response = make_response(render_template('web/weakrand-00/Handler00053.html'))
		response.set_cookie('Handler00053', 'whatever',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00053_post()

	@app.route('/api/weakrand-00/Handler00053', methods=['POST'])
	def Handler00053_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00053", "noCookieValueSupplied"))

		superstring = f'17232{param}abcd'
		bar = superstring[len('17232'):len(superstring)-5]

		import random
		from helpers.utils import mysession

		num = 'Handler00053'[13:]
		user = f'SafeRandall{num}'
		cookie = f'rememberMe{num}'
		value = str(random.SystemRandom().random())[2:]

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

