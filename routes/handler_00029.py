from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00029', methods=['GET'])
	def Handler00029_get():
		response = make_response(render_template('web/weakrand-00/Handler00029.html'))
		response.set_cookie('Handler00029', 'whatever',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00029_post()

	@app.route('/api/weakrand-00/Handler00029', methods=['POST'])
	def Handler00029_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00029", "noCookieValueSupplied"))

		import configparser
		
		bar = 'safe!'
		conf93342 = configparser.ConfigParser()
		conf93342.add_section('section93342')
		conf93342.set('section93342', 'keyA-93342', 'a-Value')
		conf93342.set('section93342', 'keyB-93342', param)
		bar = conf93342.get('section93342', 'keyB-93342')

		import random
		from helpers.utils import mysession

		num = 'Handler00029'[13:]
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

