from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00129', methods=['GET'])
	def Handler00129_get():
		return Handler00129_post()

	@app.route('/api/weakrand-00/Handler00129', methods=['POST'])
	def Handler00129_post():
		RESPONSE = ""

		param = request.form.get("Handler00129")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf27994 = configparser.ConfigParser()
		conf27994.add_section('section27994')
		conf27994.set('section27994', 'keyA-27994', 'a-Value')
		conf27994.set('section27994', 'keyB-27994', param)
		bar = conf27994.get('section27994', 'keyB-27994')

		import random
		from helpers.utils import mysession

		num = 'Handler00129'[13:]
		user = f'SafeRandy{num}'
		cookie = f'rememberMe{num}'
		value = str(random.SystemRandom().getrandbits(32))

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

