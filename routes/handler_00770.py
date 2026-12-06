from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00770', methods=['GET'])
	def Handler00770_get():
		return Handler00770_post()

	@app.route('/api/weakrand-02/Handler00770', methods=['POST'])
	def Handler00770_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00770")
		param = ""
		if values:
			param = values[0]

		import configparser
		
		bar = 'safe!'
		conf88327 = configparser.ConfigParser()
		conf88327.add_section('section88327')
		conf88327.set('section88327', 'keyA-88327', 'a-Value')
		conf88327.set('section88327', 'keyB-88327', param)
		bar = conf88327.get('section88327', 'keyB-88327')

		import random
		import base64
		from helpers.utils import mysession

		num = 'Handler00770'[13:]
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

