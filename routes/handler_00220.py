from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00220', methods=['GET'])
	def Handler00220_get():
		return Handler00220_post()

	@app.route('/api/weakrand-00/Handler00220', methods=['POST'])
	def Handler00220_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00220")
		param = ""
		if values:
			param = values[0]

		import configparser
		
		bar = 'safe!'
		conf65221 = configparser.ConfigParser()
		conf65221.add_section('section65221')
		conf65221.set('section65221', 'keyA-65221', 'a_Value')
		conf65221.set('section65221', 'keyB-65221', param)
		bar = conf65221.get('section65221', 'keyA-65221')

		import random
		import base64
		from helpers.utils import mysession

		num = 'Handler00220'[13:]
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

