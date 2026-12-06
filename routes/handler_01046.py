from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler01046', methods=['GET'])
	def Handler01046_get():
		return Handler01046_post()

	@app.route('/api/weakrand-03/Handler01046', methods=['POST'])
	def Handler01046_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf33454 = configparser.ConfigParser()
		conf33454.add_section('section33454')
		conf33454.set('section33454', 'keyA-33454', 'a_Value')
		conf33454.set('section33454', 'keyB-33454', param)
		bar = conf33454.get('section33454', 'keyA-33454')

		import random
		from helpers.utils import mysession

		num = 'Handler01046'[13:]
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

