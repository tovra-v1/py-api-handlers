from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00577', methods=['GET'])
	def Handler00577_get():
		return Handler00577_post()

	@app.route('/api/weakrand-01/Handler00577', methods=['POST'])
	def Handler00577_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00577")
		
		if headers:
			param = headers[0]

		import configparser
		
		bar = 'safe!'
		conf56077 = configparser.ConfigParser()
		conf56077.add_section('section56077')
		conf56077.set('section56077', 'keyA-56077', 'a_Value')
		conf56077.set('section56077', 'keyB-56077', param)
		bar = conf56077.get('section56077', 'keyA-56077')

		import random
		from helpers.utils import mysession

		num = 'Handler00577'[13:]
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

